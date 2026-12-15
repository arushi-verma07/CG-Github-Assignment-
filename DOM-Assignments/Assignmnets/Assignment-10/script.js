let form = document.getElementById("form");
let task = document.getElementById("task");
let list = document.getElementById("list");

form.addEventListener("submit", function(e){
    e.preventDefault();
    let li = document.createElement("li");
    li.textContent = value;
    let btn = document.createElement("button");

    btn.textContent = "Delete";

})