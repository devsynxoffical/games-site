/* Smooth scrolling (Lenis, MIT, self-hosted) + section reveal. Gamebridge API */
(function(){
const rm=matchMedia("(prefers-reduced-motion: reduce)").matches,fine=matchMedia("(pointer:fine)").matches;
const hdrH=()=>{const h=document.querySelector("header");return h?h.getBoundingClientRect().height+12:0};
/* reveal */
const st=document.createElement("style");st.textContent=".sx.rvl{opacity:0;transform:translateY(28px);transition:opacity .7s ease,transform .7s ease}.sx.rvl.in{opacity:1;transform:none}@media(prefers-reduced-motion:reduce){.sx.rvl{opacity:1;transform:none;transition:none}}";document.head.appendChild(st);
if(!rm&&"IntersectionObserver"in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}}),{rootMargin:"0px 0px -10% 0px"});
 document.querySelectorAll(".sx").forEach(s=>{if(s.getBoundingClientRect().top>innerHeight){s.classList.add("rvl");io.observe(s)}})}
/* keep modals and chat scrollable */
document.querySelectorAll(".plm,.modal,#gbc-w,#gbc-m").forEach(e=>e.setAttribute("data-lenis-prevent",""));
let L=null;
const go=(id)=>{const t=document.getElementById(id);if(!t)return false;const y=t.getBoundingClientRect().top+scrollY-hdrH();if(L)L.scrollTo(y,{duration:1.1});else scrollTo({top:y,behavior:rm?"auto":"smooth"});return true};
document.addEventListener("click",e=>{const a=e.target.closest('a[href*="#"]');if(!a)return;const u=new URL(a.href,location.href);if(u.pathname!==location.pathname||!u.hash||u.hash==="#")return;
 if(go(decodeURIComponent(u.hash.slice(1)))){e.preventDefault();history.pushState(null,"",u.hash);const h=document.querySelector("header.open");if(h)h.classList.remove("open")}});
if(location.hash)addEventListener("load",()=>setTimeout(()=>go(decodeURIComponent(location.hash.slice(1))),60));
if(rm||!fine||typeof Lenis==="undefined")return;
L=new Lenis({lerp:0.1,wheelMultiplier:1,smoothWheel:true,syncTouch:false,autoRaf:true});
window.gbLenis=L;
/* pause while a modal or open mobile menu blocks the page */
const chk=()=>{const blocked=document.querySelector(".plm.open,.modal.open,.lb.open")||(innerWidth<=600&&document.querySelector("#gbc-w.open"));blocked?L.stop():L.start()};
new MutationObserver(chk).observe(document.body,{subtree:true,attributes:true,attributeFilter:["class"]});
})();
