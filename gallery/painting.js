// The same FLX4 grid, canopy and rotor data as the Android lightweight renderer.
// The GL canvas persists across scene changes to avoid exhausting mobile contexts.
async function image(url, signal) {
  const response = await fetch(url, {signal});
  if (!response.ok) throw Error(url);
  const objectURL = URL.createObjectURL(await response.blob());
  const img = new Image();
  try {
    img.src = objectURL;
    await img.decode();
    return img;
  } finally {
    URL.revokeObjectURL(objectURL);
  }
}

function rotors(ctx, scene, hubs, [span, rise, focal, ex, ed, ez, c, s], light) {
  ctx.save();
  ctx.translate(ctx.canvas.width/2, ctx.canvas.height/2);
  ctx.scale(ctx.canvas.width/span,-ctx.canvas.height/rise);
  ctx.fillStyle = {dawn:'#cfbdb7', day:'#bac5cb', evening:'#97a5b5', dusk:'#51638d', night:'#4b648a'}[light];
  for (const [i, [x,d,z,r]] of hubs.entries()) {
    if (scene.id === 'offshore') ctx.globalAlpha = 1 - .63 * Math.min(1,Math.max(0,(d-3)/323))**3;
    for (let arm=0; arm<3; arm++) {
      const angle = .31 + 1.06*i + arm*Math.PI*2/3;
      const cs = Math.cos(angle), sn = Math.sin(angle);
      ctx.beginPath();
      for (let j=0; j<=41; j++) {
        const side = j<=20 ? 1 : -1;
        const t = Math.max(.05,(j<=20 ? j : 41-j)/20);
        const chord = side*Math.min(.015+.148*t,.049*(1-t)+.004);
        const twist = .6*(1-t)**2+.045;
        const u = Math.cos(twist)*chord+.046*t*t;
        const v = Math.sin(twist)*chord+.045*t*t+.01;
        const across = cs*u-sn*t;
        const f = d-r*(.588*across+.809*v)-ed;
        const h = z+r*(sn*u+cs*t)-ez;
        const k = focal/(f*c-h*s);
        ctx.lineTo(k*(x+r*(.809*across-.588*v)-ex), k*(f*s+h*c));
      }
      ctx.fill();
    }
  }
  ctx.restore();
}

export async function loadArt(scene, light, wide, signal) {
  const root = './art/'+scene.id+'/';
  const camera = root + (wide ? 'wide/' : '');
  const base = scene.city ? root : camera;
  const [art, foliage, grid] = await Promise.all([
    image(base+light+'.avif', signal),
    scene.canopy && image(base+light+'.webp', signal),
    fetch(camera+'depth.bin', {signal}).then(r=>{if (!r.ok) throw Error(r.url);return r.arrayBuffer()})
  ]);
  const data = new DataView(grid);
  if (data.getUint32(0,true) !== 0x34584c46) throw Error('Invalid camera data');
  const columns = data.getUint16(4,true), rows = data.getUint16(6,true);
  const lens = Array.from({length:8}, (_,i)=>data.getFloat32(i*4+8,true));
  const [span,rise,focal] = lens;
  const hubs = wide && scene.wideHubs || scene.hubs;
  let texture = art;
  if (hubs || foliage) {
    texture = document.createElement('canvas');
    texture.width = art.width;
    texture.height = art.height;
    const ctx = texture.getContext('2d');
    ctx.drawImage(art,0,0);
    if (hubs) rotors(ctx, scene, hubs, lens, light);
    if (foliage) ctx.drawImage(foliage,0,art.height-foliage.height);
  }
  // A city's two grids cover different windows on a single square-ish painting.
  const w = scene.city && !wide ? 1146 : art.width;
  const h = scene.city && wide ? 1676 : art.height;
  const region = [(art.width-w)/2,(art.height-h)/2,w,h];
  const points = new Float32Array((columns+1)*(rows+1)*5);
  const elements = new Uint32Array(columns*rows*6);
  let m = 0;
  for (let y=0;y<=rows;y++) for (let x=0;x<=columns;x++) {
    const i = y*(columns+1)+x;
    const depth = (data.getUint16(40+i*2,true)&0x7fff)*.02;
    const u=x/columns, v=y/rows;
    const margin = Math.min(u*span,(1-u)*span,v*rise,(1-v)*rise);
    const edge = Math.min(1,margin/.65);
    const travel = Math.max(0,Math.min(24,12*focal*(1/depth-1/500)))*edge*edge*(3-2*edge);
    points.set([2*u-1,1-2*v,(region[0]+u*w)/art.width,(region[1]+v*h)/art.height,travel],i*5);
    if (x<columns && y<rows) {
      const j=i+columns+1;
      elements.set([i,i+1,j,j,i+1,j+1],m);
      m+=6;
    }
  }
  const strength = scene.id==='edinburgh' ? .7 : 1;
  return {texture, region, points, elements, tilt:[strength*.0096/span,strength*.0076/rise]};
}

function graphics(canvas) {
  const gl = canvas.getContext('webgl2', {alpha:false,antialias:true});
  if (!gl) return null;
  const program = gl.createProgram();
  function shader(type, code) {
    const part=gl.createShader(type);
    gl.shaderSource(part, '#version 300 es\n'+code);
    gl.compileShader(part);
    if (!gl.getShaderParameter(part,gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(part));
    gl.attachShader(program,part);
    gl.deleteShader(part);
  }
  shader(gl.VERTEX_SHADER,`
    layout(location=0) in vec4 point;
    layout(location=1) in float depth;
    uniform vec2 scale, offset, tilt;
    out vec2 uv;
    void main() {
      gl_Position=vec4((point.xy+depth*tilt)*scale+offset,0.,1.);
      uv=point.zw;
    }`);
  shader(gl.FRAGMENT_SHADER,`
    precision highp float;
    uniform sampler2D artwork;
    in vec2 uv;
    out vec4 color;
    void main() { color = texture(artwork,uv); }`);
  gl.linkProgram(program);
  if (!gl.getProgramParameter(program,gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(program));
  gl.useProgram(program);
  const uniforms=['scale','offset','tilt'].map(k=>gl.getUniformLocation(program,k));
  gl.bindTexture(gl.TEXTURE_2D,gl.createTexture());
  for (const axis of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])
    gl.texParameteri(gl.TEXTURE_2D,axis,gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);
  gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer());
  gl.enableVertexAttribArray(0);
  gl.vertexAttribPointer(0,4,gl.FLOAT,false,20,0);
  gl.enableVertexAttribArray(1);
  gl.vertexAttribPointer(1,1,gl.FLOAT,false,20,16);
  return {
    set({texture, points, elements}) {
      gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,texture);
      gl.generateMipmap(gl.TEXTURE_2D);
      gl.bufferData(gl.ARRAY_BUFFER,points,gl.STATIC_DRAW);
      gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,elements,gl.STATIC_DRAW);
    },
    draw(x,y,dx,dy,tx,ty,n) {
      gl.viewport(0,0,canvas.width,canvas.height);
      gl.uniform2f(uniforms[0],x,y);
      gl.uniform2f(uniforms[1],dx,dy);
      gl.uniform2f(uniforms[2],tx,ty);
      gl.drawElements(gl.TRIANGLES,n,gl.UNSIGNED_INT,0);
    }
  };
}

export function viewer(stage, reduced) {
  // Render into an offscreen GL canvas, keeping a still visible when idle.
  const surface = document.createElement('canvas');
  let gl, art, view, frame;
  let zoom=1, x=0, y=0, tx=0, ty=0, aimX=0, aimY=0;
  try { gl = graphics(surface); } catch { gl = null; }
  surface.addEventListener('webglcontextlost', e=>{e.preventDefault();gl=null;draw()});
  surface.addEventListener('webglcontextrestored', ()=>{
    gl=graphics(surface);
    if (art) gl?.set(art);
    draw();
  });
  function draw() {
    if (!view) return;
    const {clientWidth:w,clientHeight:h}=stage;
    if (!w || !h) return;
    const ratio=Math.min(devicePixelRatio, 2600/Math.max(w,h),2);
    const W=Math.round(w*ratio),H=Math.round(h*ratio);
    if (view.width!==W || view.height!==H) {view.width=W;view.height=H;}
    if (surface.width!==W || surface.height!==H) {surface.width=W;surface.height=H;}
    const size=art.region[2]/art.region[3];
    const sx=zoom*Math.max(1,size*h/w), sy=zoom*Math.max(1,w/h/size);
    x=Math.max(1-sx, Math.min(sx-1,x));
    y=Math.max(1-sy, Math.min(sy-1,y));
    const ctx=view.getContext('2d',{alpha:false});
    if (gl) {
      gl.draw(sx,sy,x,-y,tx*art.tilt[0],ty*art.tilt[1],art.elements.length);
      ctx.drawImage(surface,0,0);
    } else {
      ctx.drawImage(art.texture,...art.region,W*(1-sx+x)/2,H*(1-sy+y)/2,W*sx,H*sy);
    }
  }
  function animate() {
    tx+=(aimX-tx)*.18;
    ty+=(aimY-ty)*.18;
    draw();
    frame = Math.abs(tx-aimX)+Math.abs(ty-aimY)>.008 ? requestAnimationFrame(animate) : 0;
  }
  function magnify(value,clientX=innerWidth/2,clientY=innerHeight/2) {
    const next=Math.max(1,Math.min(4,value));
    const u=2*clientX/stage.clientWidth-1, v=2*clientY/stage.clientHeight-1;
    x=next===1?0:u-(u-x)*next/zoom;
    y=next===1?0:v-(v-y)*next/zoom;
    zoom=next;
    stage.classList.toggle('zoom', zoom>1);
    draw();
  }
  return {
    show(data, reset) {
      art=data;
      const previous=view;
      view=document.createElement('canvas');
      if (reset) {zoom=1;x=y=0;stage.classList.remove('zoom');}
      gl?.set(art);
      draw();
      stage.append(view);
      if (previous) setTimeout(()=>previous.remove(),560);
      if (stage.style.backgroundImage) setTimeout(()=>{
        if (!stage.classList.contains('failed')) stage.style.backgroundImage='none';
      },560);
    },
    draw, magnify,
    get zoom() {return zoom;},
    pan(dx,dy) {x+=2*dx/stage.clientWidth;y+=2*dy/stage.clientHeight;draw();},
    move(a,b) {
      if (reduced.matches || !gl) return;
      aimX=a;aimY=b;
      if (!frame) frame=requestAnimationFrame(animate);
    }
  };
}
