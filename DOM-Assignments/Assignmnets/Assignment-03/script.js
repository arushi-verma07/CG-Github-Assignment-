let div=document.getElementById("div")
let btn=document.getElementById("btn")

let ctr = 0;
btn.addEventListener("click", function(){
    if (ctr%2==0){
        div.innerHTML = "changed";
        div.style.backgroundColor = "blue";
        crt++;
    }else{
        div.innerHTML = "Hello";
        div.style.backgroundColor="pink"
        ctr++
    }
})
