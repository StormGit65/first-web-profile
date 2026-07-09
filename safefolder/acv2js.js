

var vcbse = document.querySelector("#cbsev");
var b = document.querySelector("#cbser");
var cl1 = document.querySelector("#close1");
var cl2 = document.querySelector("#close2");
var zoom = document.querySelector("#zoom");
var imgr = document.querySelector("#imgr")
vcbse.addEventListener('click',()=>{
    if(b.style.display==="none"){
        b.style.display="flex";
    }
    else{
        b.style.display="none";
    }

})
cl1.addEventListener('click',()=>{
    if(b.style.display==="flex"){
        b.style.display="none";
    }
    else{
        b.style.display="flex";
    }

})
cl2.addEventListener('click',()=>{
    if(b.style.display==="flex"){
        b.style.display="none";
    }
    else{
        b.style.display="flex";
    }

})
zoom.addEventListener('click',()=>{
    if(imgr.style.width==="100%"){
        imgr.style.width="200%";
    }
    else{
        imgr.style.width="100%";
    }

})