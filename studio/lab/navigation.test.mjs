// Exercise the actual perspective camera and CameraControls. Only platform
// events and the view controls are simulated here. No WebGL context required.
import test from 'node:test'
import assert from 'node:assert/strict'
import { createCanvas, Path2D } from '@napi-rs/canvas'
import { Box3, PerspectiveCamera, Vector3 } from 'three'
import { navigation } from '../web/navigation.js'

function setup(t, {w=900,h=620, width=834,depth=580,height=80, point=null, bounds=null, legacy=false}={}) {
  const cube = createCanvas(264,264)
  const el = {classList:{toggle(){}}, setAttribute(){},querySelector(){return {}}}
  const nodes = {cube, speed:{value:'1'}}
  const listeners = {}
  const canvas = {
    clientWidth:w, clientHeight:h,
    getBoundingClientRect(){return {left:61,top:92}},
    addEventListener(type,fn){listeners[type]=fn},
  }
  const stub = { DOMRect:class {}, Path2D, matchMedia:()=>({matches:true}),
    window:{addEventListener(){}},
    document:{querySelectorAll:()=>[],getElementById:id=>nodes[id]??el} }
  for (const [k,v] of Object.entries(stub)) {
    const initial=Object.getOwnPropertyDescriptor(globalThis,k)
    globalThis[k]=v
    t.after(()=>{if(initial)Object.defineProperty(globalThis,k,initial);else delete globalThis[k]})
  }
  const camera=new PerspectiveCamera(26,1,3,18000)
  const hits=[]
  const nav=navigation(canvas,camera,()=>{},()=>width,()=>{},
    legacy?null:()=>({width,depth,height,bounds}),
    legacy?null:(x,y)=>{hits.push([x,y]);return point})
  nav.resize()
  nav.update()
  const xy=p=>{
    const {x,y}=p.clone().project(camera)
    return [61+w*(x+1)/2,92+h*(1-y)/2]
  }
  const input=(type,e)=>{
    let blocked=false
    listeners[type]({...e,preventDefault(){blocked=true}})
    assert.ok(blocked)
    nav.update()
  }
  return {nav,camera,hits,xy,input}
}

test('pinch in both directions stays on a raised surface at an oblique angle',t=>{
  const point=new Vector3(-212,154,-166)
  const {nav,camera,hits,xy,input}=setup(t,{point})
  const [clientX,clientY]=xy(point)
  const initial=camera.position.clone()
  for(const deltaY of [-24,-20,-25,20,25,24]){
    input('wheel',{clientX,clientY,ctrlKey:true,deltaMode:0,deltaX:0,deltaY})
    const [x,y]=xy(point)
    assert.ok(Math.hypot(x-clientX,y-clientY)<.01)
  }
  assert.ok(camera.position.distanceTo(initial)<.01)
  assert.deepEqual(hits,[[clientX,clientY]])
  nav.rotate(.2,0);nav.update()
  nav.zoom(1.1,clientX,clientY)
  nav.zoom(1.1,clientX+30,clientY)
  assert.equal(hits.length,3)
})

test('Safari gestures ignore concurrent wheel events and release the anchor at gesture end',t=>{
  const point=new Vector3(208,125,145)
  const {camera,hits,xy,input}=setup(t,{point})
  const initial=camera.position.distanceTo(point)
  const [clientX,clientY]=xy(point)
  input('gesturestart',{scale:1,clientX,clientY})
  input('gesturechange',{scale:2,clientX,clientY})
  input('wheel',{clientX,clientY,ctrlKey:true,deltaMode:0,deltaX:0,deltaY:-30})
  assert.ok(Math.abs(camera.position.distanceTo(point)-initial/2)<.01)
  input('gestureend',{})
  input('wheel',{clientX,clientY,ctrlKey:true,deltaMode:0,deltaX:0,deltaY:-10})
  assert.equal(hits.length,2)
})

test('zooming into empty space, focusing a part, orbit and Back preserve the custom view',t=>{
  const {nav,camera}=setup(t)
  nav.pan(-31,57);nav.rotate(.4,.05);nav.zoom(1.33,520,387);nav.update()
  const p=camera.position.clone(),q=camera.quaternion.clone()
  nav.focus(58,68,113,0,1,65,50);nav.update()
  assert.ok(nav.detail)
  nav.rotate(.27,.18);nav.zoom(1.4);nav.update()
  nav.back();nav.update()
  assert.ok(!nav.detail)
  assert.ok(p.distanceTo(camera.position)<.01)
  assert.ok(q.angleTo(camera.quaternion)<.0001)
})

test('every snap view frames a maximum-size panel on a wide short canvas',t=>{
  const {nav,camera}=setup(t,{w:2400,h:350,width:1800,depth:850,height:185})
  for(const view of ['front','rear','left','right','top','bottom','angle']){
    nav.fit(view);nav.update()
    for(const x of [-900,900])for(const y of [0,185])for(const z of [-425,425]){
      const p=new Vector3(x,y,z).project(camera)
      assert.ok(Math.abs(p.x)<.92&&Math.abs(p.y)<.72&&Math.abs(p.z)<1,view+' '+p.toArray())
    }
    const start=camera.position.length()
    nav.zoom(.8);nav.update()
    assert.ok(camera.position.length()>start,view)
  }
})

test('the earlier Studio camera still accepts a width-only model',t=>{
  const {nav,camera}=setup(t,{legacy:true})
  nav.fit('top');nav.update()
  nav.zoom(1.2,410,318);nav.update()
  assert.ok(Number.isFinite(camera.position.length()))
  assert.equal(camera.far,18000)
})

test('a display overhanging the chassis stays inside the side and top views', t=>{
  const bounds=new Box3(new Vector3(-364,0,-288),new Vector3(364,165,192))
  const {nav,camera}=setup(t,{width:728,depth:378,height:78,bounds})
  for(const view of ['left','right','top','bottom']){
    nav.fit(view,true);nav.update()
    for(const x of [-364,364])for(const y of [0,165])for(const z of [-288,192]){
      const p=new Vector3(x,y,z).project(camera)
      assert.ok(Math.abs(p.x)<.92&&Math.abs(p.y)<.75,view+' '+p.toArray())
    }
  }
})
