function chart(slots,p,pick){
 let x=180,w=690/slots.length,h=88+p.length*51,j=slots.indexOf(pick)
 let s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 '+h+'" font-family="Arial,sans-serif" font-size="15" fill="#162e32">'
 function label(x,y,l){s+='<text x="'+x+'" y="'+y+'">'+l+'</text>'}
 function rect(x,y,width,height,c,r=2){s+='<rect x="'+x+'" y="'+y+'" width="'+width+'" height="'+height+'" rx="'+r+'" fill="'+c+'"/>'}
 rect(0,0,900,h,'#f3f6ef',18);label(22,31,'START TIME')
 slots.forEach((v,k)=>{let a=v.rows[0].a;if(a.min%180===0)label(x+k*w,31,clock(a.min).slice(0,2))})
 p.forEach((a,i)=>{
 let y=46+i*51;label(22,y+21,a.name.slice(0,16).replace(/[<>&]/g,''))
 slots.forEach((v,k)=>rect(x+k*w,y,w-.7,32,v.count===p.length?'#079276':v.rows[i].ok?'#aadac8':'#dee5e0'))
 })
 if(j>=0){rect(x+j*w-1,39,w+2,h-63,'#fc834c',3);label(22,h-14,'Selected start');label(Math.min(x+j*w,826),h-14,clock(pick.rows[0].a.min))}
 return s+'</svg>'
}
if(typeof module!=='undefined'){global.clock=require('./engine').clock;module.exports=chart}
