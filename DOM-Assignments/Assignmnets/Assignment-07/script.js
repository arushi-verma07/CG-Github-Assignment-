let inc=document.getElementById("inc")
let dec=document.getElementById("dec")
let reset=document.getElementById("reset")

let count=document.getElementById("count")

let number = 0;

inc.addEventListener("click", function(){
    number = number +1;
    count.innerText = number;

    if(number > 0){
        count.style.color = "green"; 
    }
})

dec.addEventListener("click", function() {

    number = number - 1;

    count.innerText = number;

    if (number < 0) {
        count.style.color = "red";
    }

});

reset.addEventListener("click", function() {

    number = 0;

    count.innerText = number;

    count.style.color = "black";

});