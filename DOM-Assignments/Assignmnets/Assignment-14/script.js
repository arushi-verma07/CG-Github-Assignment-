let para1= document.getElementById("para1")
let para2= document.getElementById("para2")
let btn = document.getElementById("btn")

btn.addEventListener("click", function(){
    para1.textContent=para2.textContent
})