# Base para las pruebas con 2 jugadores de verdad (antes vivía al principio de test_fair.py).
# Abre el juego con un three.js de mentira (STUB2) y deja open_game(ctx,nombre) y page_html listos.
import asyncio, re, sys
import os; src0=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'test_real_mp.py')).read()   # (el de esta carpeta, no una copia vieja)
exec(src0.split('async def open_game')[0])
STUB2=STUB2.replace("setScalar(s){return this.set(s,s,s)}}","setScalar(s){return this.set(s,s,s)} sub(v){this.x-=v.x;this.y-=v.y;this.z-=v.z;return this} normalize(){const l=this.length()||1;return this.multiplyScalar(1/l)} distanceTo(v){return Math.hypot(this.x-v.x,this.y-v.y,this.z-v.z)} divideScalar(s){return this.multiplyScalar(1/s)} dot(v){return this.x*v.x+this.y*v.y+this.z*v.z} applyMatrix4(){return this} applyQuaternion(){return this} negate(){return this.multiplyScalar(-1)} setLength(l){return this.normalize().multiplyScalar(l)}}")
src=open('/home/claude/mundo-peluche.html').read()
src=src.replace('const myStain=newStain();','const myStain=newStain(); window.__P=()=>player; window.__mp=()=>mp;')
src=src.replace('const MINIS=[];','const MINIS=[]; window.__MG={MINIS, get M(){return player.mg}, start:d=>startMini(d), input:(k,d)=>mgInput(k,d), coins:()=>coins, bW:(e,a,b,c)=>bW(e,a,b,c), acts:()=>{const a=mgActions(); return a&&a[0]&&a[0].label;}};')
page_html='<!doctype html><meta charset=utf-8><style>[hidden]{display:none!important}</style>'+src
exec('async def open_game'+src0.split('async def open_game')[1].split('async def m():')[0])
