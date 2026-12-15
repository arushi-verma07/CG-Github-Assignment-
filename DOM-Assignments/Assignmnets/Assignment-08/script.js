let btn = document.getElementById("btn");

let isDark = false;

btn.addEventListener("click", function(){
    if(isDark == false){
        document.body.style.backgroundColor = "black";
        document.body.style.color = "white";

        btn.innerText = "Light Mode"

        isDark = true;
    }
    else{
        document.body.style.backgroundColor = "White";
        document.body.style.color = "black";

        btn.innerText = "Dark Mode";

        isDark = false;

    }
})

