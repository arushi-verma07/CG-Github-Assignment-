let btn=document.getElementById("btn")
let head=document.getElementById("head")

btn.addEventListener("click", changeFunc)

function changeFunc(){
    head.style.color = "red";
    head.style.fontSize= "40px";
    head.style.backgroundColor="yellow"
}