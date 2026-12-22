const cache=new Map()
function local(ms,z){
 if(!cache.has(z))cache.set(z,new Intl.DateTimeFormat('en-GB',{timeZone:z,hourCycle:'h23',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit'}))
 let p=Object.fromEntries(cache.get(z).formatToParts(ms).map(x=>[x.type,x.value]))
 return {date:p.year+'-'+p.month+'-'+p.day,min:p.hour*60 + +p.minute}
}
function clock(m){return String(Math.floor(m/60)).padStart(2,'0')+':'+String(m%60).padStart(2,'0')}
function scoreDate(date,people,length){
 let base=Date.parse(date+'T00:00Z'),slots=[],memo=people.map(()=>new Map())
 function at(t,i){if(!memo[i].has(t))memo[i].set(t,local(t,people[i].zone));return memo[i].get(t)}
 for(let t=base-14*3600000;t<base+36*3600000;t+=900000){
  if(at(t,0).date!==date)continue
  let rows=people.map((p,i)=>{
   let a=at(t,i),b=at(t+length*60000,i),width=(p.end-p.start+1440)%1440,margin=Infinity
   for(let k=0;k<length;k+=15){
    let delta=(at(t+k*60000,i).min-p.start+1440)%1440
    margin=Math.min(margin,delta,width-delta-15)
   }
   return {a,b,ok:margin>=0,margin}
  })
  slots.push({t,rows,count:rows.filter(r=>r.ok).length,buffer:Math.min(...rows.map(r=>r.margin))})
 }
 return {slots,ranked:slots.slice().sort((a,b)=>b.count-a.count||b.buffer-a.buffer||a.t-b.t)}
}
function ics(t,len){
 const stamp=n=>new Date(n).toISOString().replace(/[-:]/g,'').split('.')[0]+'Z'
 return ['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//StudyOverlap//EN','BEGIN:VEVENT','UID:'+t+'-'+len+'@studyoverlap.local','DTSTAMP:'+stamp(Date.now()),'DTSTART:'+stamp(t),'DTEND:'+stamp(t+len*60000),'SUMMARY:Study session','END:VEVENT','END:VCALENDAR',''].join('\r\n')
}
if(typeof module!=='undefined')module.exports={local,clock,scoreDate,ics}
