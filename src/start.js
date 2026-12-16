(d=>{d.classList.add("js");let seen=1;try{seen=sessionStorage.az;sessionStorage.az=1}catch(e){}
const nav=performance.getEntriesByType("navigation")[0];
if((!seen||nav&&nav.type=="reload")&&!location.hash&&!matchMedia("(prefers-reduced-motion:reduce)").matches)d.classList.add("intro")})(document.documentElement)
