const $=id=>document.getElementById(id), zones=[...new Set(['UTC','Asia/Shanghai','Africa/Mogadishu','America/New_York',...Intl.supportedValuesOf('timeZone')])]
let people,slots,ranked,pick,message
const option=(v,t)=>new Option(t,v)
function init(){
 people=[{name:'Ahmed',zone:'Asia/Shanghai',start:1080,end:1380},{name:'Asha',zone:'Africa/Mogadishu',start:780,end:1080},{name:'Sam',zone:'America/New_York',start:480,end:720}]
 $('date').value=local(Date.now()+86400000,people[0].zone).date;$('len').value=60;$('demo').textContent='Example group · Edit to start';draw()
}
function draw(){
 $('people').replaceChildren()
 people.forEach((person,i)=>{
 const row=document.createElement('div');row.className='line'
 for(const [key,label] of Object.entries({name:'Name',zone:'Time zone',start:'Free from',end:'Until'})){
 const box=document.createElement('label'),el=document.createElement(key==='name'?'input':'select')
 box.textContent=label
 if(key==='name')el.maxLength=16
 else if(key==='zone')zones.forEach(z=>el.add(option(z,z.replaceAll('_',' '))))
 else for(let m=0;m<1440;m+=15)el.add(option(m,clock(m)))
 el.value=person[key]
 el.oninput=()=>{person[key]=['start','end'].includes(key)?Number(el.value):el.value;update()}
 box.append(el);row.append(box)
 }
 const del=document.createElement('button');del.textContent='×';del.setAttribute('aria-label','Remove student '+(i+1));del.disabled=people.length<=2;del.onclick=()=>{people.splice(i,1);draw();update()};row.append(del);$('people').append(row)
 })
 $('add').disabled=people.length>=8;update(false)
}
function update(edit=true){
 if(edit)$('demo').textContent='Custom group'
 const d=$('date').value
 if(!d||people.some(p=>p.start===p.end||!p.name.trim())){
 $('result').textContent='Enter a date, names and different start and end times.'
 for(let id of ['tag','track','times','note','choices','all','hint'])$(id).replaceChildren()
 $('copy').disabled=$('save').disabled=true;slots=[];return
 }
 ;({slots,ranked}=scoreDate(d,people,+$('len').value))
 $('all').replaceChildren(...slots.map((v,i)=>option(i,clock(v.rows[0].a.min)+' · '+v.count+'/'+people.length+' free · '+new Date(v.t).toISOString().slice(11,16)+' UTC')))
 $('hint').textContent=people[0].zone+' · '+ranked.filter(s=>s.count===people.length).length+' shared starts. Select a column to compare.'
 $('choices').replaceChildren()
 for(let v of ranked.filter(v=>v.count===people.length).slice(0,5)){
 let btn=document.createElement('button');btn.textContent=clock(v.rows[0].a.min);btn.onclick=()=>choose(v);$('choices').append(btn)
 }
 choose(ranked[0])
}
function choose(v){
 pick=v;$('note').textContent='';$('all').value=slots.indexOf(v)
 const ok=v.count===people.length
 $('tag').textContent=(v===ranked[0]?'BEST MATCH':'PREVIEW')+' · '+v.count+' OF '+people.length+' AVAILABLE'
 $('result').textContent=ok?clock(v.rows[0].a.min)+' · '+v.buffer+' min minimum buffer':ranked[0].count===people.length?'Someone is busy. Try a green start.':'No shared start. Shorten the session or adjust hours.'
 $('times').replaceChildren();message='Study session · '+$('len').value+' min · '+new Date(v.t).toISOString().slice(0,16).replace('T',' ')+' UTC'
 v.rows.forEach(({a,b,ok},i)=>{
 let div=document.createElement('div'),title=document.createElement('small'),time=document.createElement('b')
 title.textContent=people[i].name+' · '+a.date+(ok?'':' · BUSY')
 time.textContent=clock(a.min)+' – '+(a.date!==b.date?b.date+' ':'')+clock(b.min)
 div.append(title,time);$('times').append(div);message+='\n'+title.textContent+' · '+time.textContent+' ('+people[i].zone+')'
 })
 $('track').innerHTML=chart(slots,people,v);$('copy').disabled=$('save').disabled=!ok
}
$('track').onclick=e=>{if(!slots.length)return;let r=$('track').firstChild.getBoundingClientRect(),i=Math.floor(((e.clientX-r.left)*900/r.width-180)*slots.length/690);if(slots[i])choose(slots[i])}
$('copy').onclick=async()=>{try{await navigator.clipboard.writeText(message);$('note').textContent='Group message copied.'}catch{$('note').textContent=message}}
$('save').onclick=()=>{let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([ics(pick.t,+$('len').value)],{type:'text/calendar'}));a.download='study-session.ics';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1500)}
$('all').onchange=e=>choose(slots[e.target.value])
$('add').onclick=()=>{people.push({name:'Student '+(people.length+1),zone:'UTC',start:540,end:1020});draw();update()}
$('date').onchange=$('len').onchange=()=>update()
$('reset').onclick=init
init()
