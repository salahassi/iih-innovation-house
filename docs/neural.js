(() => {
  'use strict';

  const TAU = 2 * Math.PI;
  const descriptions = [
    'Identify the needs, data, and ownership behind a use case.',
    'Connect the data and engineering needed to build the solution.',
    'Prepare the teams and workflows that will use it.',
    'Evaluate results against the agreed measures of success.',
    'Extend a proven capability to additional teams and uses.'
  ];
  const clamp = (value, min = 0, max = 1) => Math.min(max, Math.max(min, value));
  function generator(seed) {
    return () => {
      seed = (Math.imul(1664525, seed) + 1013904223) >>> 0;
      return seed / 4294967296;
    };
  }

  // Each ribbon is a sampled 3D curve. Stage changes transform the same points,
  // preserving a continuous surface through every transition.
  function geometry() {
    const random = generator(78323);
    const position = [], optics = [], families = [];
    const add = (x, y, z, hue, light, size, family) => {
      position.push(x, y, z);
      optics.push(clamp(hue), light, size, random());
      families.push(family);
    };
    for (let strand = 0; strand < 100; strand++) {
      const band = Math.floor(strand / 5);
      const within = strand % 5;
      const base = -1.48 + 2.96 * (band + (.17 + .66 * within / 4)) / 20;
      const count = 158;
      const seed = random();
      for (let i = 0; i <= count; i++) {
        const q = i / count * TAU;
        const latitude = base + Math.cos(base) * (
          .23 * Math.sin(2 * q - 1.3 * base) + .112 * Math.cos(3 * q + 2.2 * base)
        );
        const a = q + .52 * Math.sin(base * 1.7) + .06 * Math.sin(4 * q + base);
        const radius = .94 + .073 * Math.sin(3 * q - 2 * base) + .036 * Math.sin(3 * base + q);
        const x = Math.cos(latitude) * Math.cos(a) * radius;
        const y = Math.sin(latitude) * (.92 + .043 * Math.sin(2 * q + base));
        const z = Math.cos(latitude) * Math.sin(a) * radius;
        const hue = .36 - .39 * y + .39 * x + .14 * Math.cos(q + base);
        const hot = .53 + .31 * Math.pow(.5 + .5 * Math.cos(2 * q - 3 * base - .5), 3);
        const size = (within === 0 ? 1.15 : .86) * (.85 + .32 * random());
        add(x, y, z, hue, hot * (.70 + .42 * seed), size, 0);
      }
    }

    // Closely spaced, high-energy streams trace the same folds at a finer pitch.
    for (let group=0;group<4;group++) {
      for (let strand=0;strand<8;strand++) {
        const base=[-1.03,-.38,.28,.88][group]+(strand-3.5)*.014;
        for(let i=0;i<265;i++){
          const q=i/264*TAU;
          const latitude=base+Math.cos(base)*(.23*Math.sin(2*q-1.3*base)+.112*Math.cos(3*q+2.2*base));
          const a=q+.52*Math.sin(base*1.7)+.06*Math.sin(4*q+base);
          const radius=.948+.073*Math.sin(3*q-2*base)+.036*Math.sin(3*base+q);
          const x=Math.cos(latitude)*Math.cos(a)*radius, y=Math.sin(latitude)*(.925+.043*Math.sin(2*q+base)),z=Math.cos(latitude)*Math.sin(a)*radius;
          const light=(.48+.64*Math.pow(.5+.5*Math.cos(2*q-2*base-.5),1.7))*(.65+.35*Math.cos((strand-3.5)*.31));
          add(x,y,z,.35-.38*y+.4*x+.11*Math.cos(q+base),light,1.16,0);
        }
      }
    }
    // Slender counter-wound filaments give the surface a woven, volumetric topology.
    for (let strand = 0; strand < 40; strand++) {
      const a = strand / 40 * TAU;
      const c = 83;
      for (let i = 0; i <= c; i++) {
        const v = (i / c - .5) * Math.PI;
        const q = a + .92 * Math.sin(2.1 * v + .36 * Math.cos(a)) + .31 * Math.sin(v * 3 - a);
        const r = .95 + .10 * Math.cos(a * 3 + v * 2.5);
        const x = r * Math.cos(v) * Math.cos(q);
        const y = .96 * Math.sin(v);
        const z = r * Math.cos(v) * Math.sin(q);
        add(x, y, z, .38 + .39 * x - .32 * y, .24 + .16 * random(), .67 + .35 * random(), 1);
      }
    }

    // A discontinuous inner shell remains visible through the front surface.
    for (let k = 0; k < 25; k++) {
      const v = (k / 24 - .5) * 2.55;
      const c = 69;
      for (let i = 0; i <= c; i++) {
        const t = TAU * i / c + .55 * Math.sin(1.7 * v);
        const r = .49 + .067 * Math.sin(3 * t + v * 2);
        add(r * Math.cos(v) * Math.cos(t), r * Math.sin(v),
          r * Math.cos(v) * Math.sin(t), .15 + .15 * Math.cos(t),
          .18 + .24 * Math.pow(.5 + .5 * Math.cos(v * 2 + t), 3), .7, 2);
      }
    }

    // The rotating nucleus is a smaller pair of interlocked harmonic shells.
    for(let stripe=0;stripe<21;stripe++){
      const lat=(stripe/20-.5)*2.30;
      for(let i=0;i<90;i++){
        const q=i/90*TAU+.34*Math.sin(lat*2);
        const v=lat+.30*Math.cos(lat)*Math.sin(q*2+lat);
        const r=.26+.042*Math.sin(3*q+2*v);
        add(r*Math.cos(v)*Math.cos(q),r*Math.sin(v),r*Math.cos(v)*Math.sin(q),.12+.15*Math.sin(q),
            .58+.65*Math.pow(.5+.5*Math.sin(q-lat),2),1.03,2);
      }
    }
    // Orbital traces have physical thickness and occasional individual markers.
    for (let ring = 0; ring < 3; ring++) {
      const radius = [1.49, 1.32, 1.17][ring];
      const tilt = [.47, -1.02, .88][ring], roll = [-.19, .53, .87][ring];
      const c = 412;
      for (let i = 0; i <= c; i++) {
        const a = i / c * TAU + .53 * ring;
        const x = radius * Math.cos(a), s = radius * Math.sin(a);
        const y = s * Math.sin(tilt), z = s * Math.cos(tilt);
        const px = x * Math.cos(roll) - y * Math.sin(roll);
        const py = x * Math.sin(roll) + y * Math.cos(roll);
        const isBeacon = ((i + 37 * ring) % 137) === 0;
        add(px, py, z, ring === 1 ? .78 : .11,
          isBeacon ? 1.38 : .30 + .32 * Math.pow(.5 + .5 * Math.cos(a + ring), 3),
          isBeacon ? 2.9 : .68, 3);
      }
    }
    // Isolated particles stay close to the surface to retain a clear silhouette.
    for (let i = 0; i < 425; i++) {
      const y = random() * 2 - 1, q = random() * TAU;
      const r = 1 + Math.pow(random(), 3) * .31, cs = Math.sqrt(1 - y * y);
      add(r * cs * Math.cos(q), r * y, r * cs * Math.sin(q),
        .2 + .64 * random(), .22 + random() * .4, .6 + random() * .8, 4);
    }
    return {
      coordinates: new Float32Array(position), optics: new Float32Array(optics),
      families: new Uint8Array(families)
    };
  }

  const stageShape = [
    [0, 0, 0, 0], [.93, .07, .26, -.18], [-.67, .53, -.18, .21],
    [.38, -.31, -.28, -.25], [-.25, -.59, .35, .21]
  ];
  function form(stuff, state) {
    const original = stuff.coordinates, out = new Float32Array(original.length);
    const [twist, expand, lift, shear] = stageShape[state];
    for (let i = 0; i < original.length; i += 3) {
      const x = original[i], y = original[i + 1], z = original[i + 2];
      const family = stuff.families[i / 3];
      const r = Math.hypot(x, z);
      const spin = twist * (y * 1.45 + .40 * Math.sin(2 * r + y));
      const c = Math.cos(spin), s = Math.sin(spin);
      const growth = 1 + expand * (.46 - .86 * y * y)
        + (family === 2 ? state * .045 : 0);
      out[i] = (x * c - z * s) * growth + shear * y;
      out[i + 1] = y * (1 + lift) + .12 * expand * Math.sin(3 * x + z);
      out[i + 2] = (x * s + z * c) * growth;
    }
    return out;
  }

  const renderParams = {yaw: -.18, pitch: -.19, roll: -.31, scaleX: 3.23, scaleY: 2.44};

  function projection(t) {
    const yaw = renderParams.yaw + .105 * t;
    const pitch = renderParams.pitch + .055 * Math.sin(t * .21);
    const roll = renderParams.roll;
    const cy = Math.cos(yaw), sy = Math.sin(yaw);
    const cx = Math.cos(pitch), sx = Math.sin(pitch);
    const cz = Math.cos(roll), sz = Math.sin(roll);
    // A static 3 × 3 camera matrix is shared by the GPU and software view.
    return new Float32Array([
      cz * cy - sz * sx * sy, sz * cy + cz * sx * sy, -cx * sy,
      -sz * cx, cz * cx, sx,
      cz * sy + sz * sx * cy, sz * sy - cz * sx * cy, cx * cy
    ]);
  }

  // The bright particle colors are illuminated tints of the IIH logo's inks.
  const colorRamps = {
    background: [7, 15, 41],
    raspberry: [243, 73, 141],
    plum: [183, 62, 143],
    orchid: [170, 122, 215],
    highlight: [255, 226, 240]
  };
  function shaderColor(color) {
    return 'vec3(' + color.map(channel => (channel / 255).toFixed(4)).join(',') + ')';
  }

  const vertexSource = `
    attribute vec3 positionA;
    attribute vec3 positionB;
    attribute vec4 optics;
    uniform mat3 camera;
    uniform vec2 scale;
    uniform float dpr;
    uniform float viewportScale;
    uniform float phase;
    uniform float time;
    varying vec3 pigment;
    varying float intensity;
    void main(){
      vec3 p=camera*mix(positionA,positionB,phase);
      float perspective=3.7/(3.7-p.z*.52);
      gl_Position=vec4(p.x*scale.x*perspective,p.y*scale.y*perspective,0.,1.);
      float depth=clamp(.48+.54*p.z,0.,1.);
      vec3 raspberry=${shaderColor(colorRamps.raspberry)};
      vec3 plum=${shaderColor(colorRamps.plum)};
      vec3 orchid=${shaderColor(colorRamps.orchid)};
      pigment=mix(raspberry,plum,smoothstep(.10,.55,optics.x));
      pigment=mix(pigment,orchid,smoothstep(.46,.94,optics.x));
      float edge=pow(max(0.,1.-abs(p.z)*.89),3.);
      float beam=pow(.5+.5*cos(4.8*p.y+2.55*p.x-time*.62),8.);
      intensity=optics.y*(.21+1.13*depth*depth+.58*edge)*(.92+.50*beam)*1.35;
      pigment=mix(pigment,${shaderColor(colorRamps.highlight)},clamp((intensity-.36)*.60,0.,.54));
      float radius=(1.06+.87*depth+.35*edge)*optics.z;
      gl_PointSize=clamp(radius*viewportScale*dpr*1.88,1.2,10.5*dpr);
    }`;
  const fragmentSource = `
    precision mediump float;
    varying vec3 pigment;
    varying float intensity;
    void main(){
      vec2 xy=gl_PointCoord-.5;
      float dist=dot(xy,xy);
      float strength=max(0.,exp(-dist*18.)-.011);
      gl_FragColor=vec4(pigment*intensity*strength,0.);
    }`;

  function webGLRenderer(canvas, geom, forms) {
    const gl = canvas.getContext('webgl', {
      alpha:true, premultipliedAlpha:false, antialias:false, depth:false,
      stencil:false, preserveDrawingBuffer:false, powerPreference:'low-power'
    });
    if (!gl) return null;
    function shader(type, code) {
      const shaderObject = gl.createShader(type);
      gl.shaderSource(shaderObject, code); gl.compileShader(shaderObject);
      if (!gl.getShaderParameter(shaderObject, gl.COMPILE_STATUS)) throw new Error('Sculpture shader unavailable');
      return shaderObject;
    }
    const program = gl.createProgram();
    gl.attachShader(program, shader(gl.VERTEX_SHADER, vertexSource));
    gl.attachShader(program, shader(gl.FRAGMENT_SHADER, fragmentSource));
    gl.linkProgram(program);
    if (!gl.getProgramParameter(program, gl.LINK_STATUS)) throw new Error('Sculpture program unavailable');
    gl.useProgram(program);
    const locations = {};
    for (const key of ['camera','scale','dpr','viewportScale','phase','time']) locations[key]=gl.getUniformLocation(program,key);
    const attributes = {};
    for (const key of ['positionA','positionB','optics']) {
      attributes[key]=gl.getAttribLocation(program,key); gl.enableVertexAttribArray(attributes[key]);
    }
    const buffer = (data) => {
      const item = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,item);
      gl.bufferData(gl.ARRAY_BUFFER,data,gl.STATIC_DRAW); return item;
    };
    const geometryBuffers = forms.map(buffer);
    const transitionBuffer = gl.createBuffer();
    const opticsBuffer = buffer(geom.optics);
    const bind = (name,item,size) => {
      gl.bindBuffer(gl.ARRAY_BUFFER,item);
      gl.vertexAttribPointer(attributes[name],size,gl.FLOAT,false,0,0);
    };
    bind('optics',opticsBuffer,4);
    gl.clearColor(...colorRamps.background.map(channel => channel / 255),1);
    gl.disable(gl.DEPTH_TEST); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE,gl.ONE);
    let w = 0, h = 0, density = 1;
    return {
      size(width,height,dpr) {
        w=width; h=height; density=dpr;
        canvas.width=Math.round(w*dpr); canvas.height=Math.round(h*dpr);
        gl.viewport(0,0,canvas.width,canvas.height);
      },
      transition(from,to) {
        gl.bindBuffer(gl.ARRAY_BUFFER,transitionBuffer);
        gl.bufferData(gl.ARRAY_BUFFER,from,gl.DYNAMIC_DRAW);
        bind('positionA',transitionBuffer,3); bind('positionB',geometryBuffers[to],3);
      },
      draw(phase,t) {
        const scale=Math.min(w/renderParams.scaleX,h/renderParams.scaleY);
        // Opaque base is essential for a transparent canvas with additive points.
        gl.clear(gl.COLOR_BUFFER_BIT);
        gl.uniformMatrix3fv(locations.camera,false,projection(t));
        gl.uniform2f(locations.scale,2*scale/w,2*scale/h);
        gl.uniform1f(locations.dpr,density);
        gl.uniform1f(locations.viewportScale,clamp(scale/155,.67,1.35));
        gl.uniform1f(locations.phase,phase); gl.uniform1f(locations.time,t);
        gl.drawArrays(gl.POINTS,0,geom.families.length);
      }
    };
  }

  function softwareRenderer(canvas, geom, forms) {
    const ctx=canvas.getContext('2d',{alpha:false});
    if (!ctx) return null;
    let w,h,scale,dpr,from,to;
    // Batch a reduced sample into color buckets on devices without a GPU context.
    const bins=Array.from({length:48},()=>[]);
    function smoothstep(low, high, value) {
      const t = clamp((value - low) / (high - low));
      return t * t * (3 - 2 * t);
    }
    const shades = bins.map((_, index) => {
      const hue = Math.floor(index / 8) / 5;
      const light = (index % 8 + 1) / 8;
      const plumWeight = smoothstep(.10, .55, hue);
      const orchidWeight = smoothstep(.46, .94, hue);
      const highlightWeight = clamp((light - .36) * .60, 0, .54);
      const color = colorRamps.raspberry.map((raspberry, channel) => {
        const plum = raspberry + (colorRamps.plum[channel] - raspberry) * plumWeight;
        const orchid = plum + (colorRamps.orchid[channel] - plum) * orchidWeight;
        return Math.round(orchid + (colorRamps.highlight[channel] - orchid) * highlightWeight);
      });
      return `rgba(${color.join(',')},${.04 + .75 * light * light})`;
    });
    const background = `rgb(${colorRamps.background.join(',')})`;
    return {
      size(width,height,pixelRatio) {
        w=width;h=height;dpr=pixelRatio;
        canvas.width=Math.round(w*dpr);canvas.height=Math.round(h*dpr);
        ctx.setTransform(dpr,0,0,dpr,0,0);scale=Math.min(w/renderParams.scaleX,h/renderParams.scaleY);
      },
      transition(a,b){from=a;to=forms[b];},
      draw(phase,t) {
        ctx.globalCompositeOperation='source-over';ctx.fillStyle=background;ctx.fillRect(0,0,w,h);
        ctx.globalCompositeOperation='lighter';const m=projection(t);
        for(const group of bins) group.length=0;
        for(let n=0;n<geom.families.length;n+=2) {
          const i=n*3,k=n*4;
          const x=from[i]+(to[i]-from[i])*phase,y=from[i+1]+(to[i+1]-from[i+1])*phase,z=from[i+2]+(to[i+2]-from[i+2])*phase;
          const xw=m[0]*x+m[3]*y+m[6]*z,yw=m[1]*x+m[4]*y+m[7]*z,zw=m[2]*x+m[5]*y+m[8]*z;
          const d=3.7/(3.7-.52*zw),depth=clamp(.48+.54*zw),edge=Math.pow(Math.max(0,1-Math.abs(zw)*.89),3);
          const light=geom.optics[k+1]*(.21+1.13*depth*depth+.58*edge)*1.35*(.92+.50*Math.pow(.5+.5*Math.cos(4.8*yw+2.55*xw-.62*t),8));
          const bin=Math.min(5,Math.floor(geom.optics[k]*6))*8+Math.min(7,Math.floor(light*9));
          bins[bin].push(w*.5+xw*scale*d,h*.5-yw*scale*d,(1.05+.85*depth)*geom.optics[k+2]*clamp(scale/155,.67,1.35));
        }
        for(let b=0;b<bins.length;b++){
          ctx.fillStyle=shades[b];ctx.beginPath();const a=bins[b];
          for(let i=0;i<a.length;i+=3) ctx.rect(a[i],a[i+1],a[i+2],a[i+2]);
          ctx.fill();
        }
      }
    };
  }

  function initialize(root) {
    let canvas=root.querySelector('canvas');
    const panel=root.querySelector('[data-nx-panel]'), play=root.querySelector('[data-nx-play]');
    const tabs=Array.from(root.querySelectorAll('[data-nx-stage]'));
    const reduce=matchMedia('(prefers-reduced-motion: reduce)');
    let paused=reduce.matches, visible=false, active=0, from, target, elapsed=0, phase=1;
    let last=0, frame=0, ready=false, renderer, geo, forms;
    function resize(){
      if(!ready)return;
      const area=canvas.parentElement.getBoundingClientRect();
      if(area.width<1||area.height<1)return;
      renderer.size(area.width,area.height,Math.min(devicePixelRatio||1,1.8));
      renderer.draw(phase,elapsed);
    }
    function updatePlay() {
      const label=paused?'Play visualization':'Pause visualization';
      play.setAttribute('aria-label',label);play.title=label;play.dataset.paused=String(paused);
    }
    function begin() {
      if(ready || !root.isConnected) return;
      geo=geometry();forms=stageShape.map((_,k)=>form(geo,k));
      try { renderer=webGLRenderer(canvas,geo,forms); } catch { renderer=null; }
      if(!renderer){
        const replacement=canvas.cloneNode(false);
        canvas.replaceWith(replacement);canvas=replacement;
        renderer=softwareRenderer(canvas,geo,forms);
      }
      if(!renderer) return;
      ready=true;from=forms[active];target=forms[active];
      renderer.transition(from,active);resize();root.dataset.rendered='true';
      updatePlay();play.hidden=false;
      canvas.addEventListener('webglcontextlost',e=>{
        e.preventDefault();cancelAnimationFrame(frame);frame=0;
        ready=false;delete root.dataset.rendered;play.hidden=true;
      });
      canvas.addEventListener('webglcontextrestored',()=>{begin();schedule();},{once:true});
    }
    function tick(now) {
      frame=0;
      if(!ready || !visible || document.hidden || (paused && phase===1))return;
      if(last && now-last < 32){schedule();return;}
      const dt=last?Math.min((now-last)/1000,.09):0;
      last=now;
      if(!paused) elapsed+=dt;
      if(phase<1) phase=clamp(phase+dt/1.15);
      const eased=phase*phase*(3-2*phase);
      renderer.draw(eased,elapsed);schedule();
    }
    function schedule() {
      if(ready && visible && !document.hidden && (!paused||phase<1) && !frame) frame=requestAnimationFrame(tick);
    }
    function visibility() {
      if(!visible||document.hidden){cancelAnimationFrame(frame);frame=0;last=0;return;}
      begin();schedule();
    }
    function select(index,focus=false) {
      if(index===active && !focus) return;
      if(ready) {
        const blend=phase*phase*(3-2*phase);
        const blended=new Float32Array(target.length);
        for(let i=0;i<blended.length;i++) blended[i]=from[i]+(target[i]-from[i])*blend;
        from=blended;target=forms[index];phase=reduce.matches||paused?1:0;
        renderer.transition(from,index);renderer.draw(phase,elapsed);
      }
      active=index;
      tabs.forEach((tab,i)=>{
        tab.setAttribute('aria-selected',String(i===active));tab.tabIndex=i===active?0:-1;
      });
      if(focus) tabs[index].focus();
      root.querySelector('[data-nx-index]').textContent='0'+(active+1)+' / 05';
      panel.setAttribute('aria-labelledby',tabs[index].id);
      panel.textContent=descriptions[index];
      schedule();
    }
    tabs.forEach((tab,i)=>{
      tab.addEventListener('click',()=>select(i));
      tab.addEventListener('keydown',event=>{
        const keys={ArrowLeft:(i+4)%5,ArrowRight:(i+1)%5,Home:0,End:4};
        if(event.key in keys){event.preventDefault();select(keys[event.key],true);}
      });
    });
    play.addEventListener('click',()=>{
      paused=!paused;updatePlay();
      if(paused){cancelAnimationFrame(frame);frame=0;last=0;phase=1;renderer.draw(1,elapsed);}
      else schedule();
    });
    reduce.addEventListener('change',()=>{
      paused=reduce.matches;updatePlay();
      if(paused && ready){phase=1;renderer.draw(1,elapsed);}
      schedule();
    });
    root.dataset.interactive='true';
    if('ResizeObserver' in window) new ResizeObserver(resize).observe(canvas.parentElement);
    else window.addEventListener('resize',resize,{passive:true});
    document.addEventListener('visibilitychange',visibility);
    if('IntersectionObserver' in window){
      new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;visibility();}).observe(root);
    }else{visible=true;visibility();}
  }
  document.querySelectorAll('[data-neural-explorer]').forEach(initialize);
})();
