let input = document.getElementById("input");
let count = document.getElementById("count");

input.addEventListener("input", function () {

    let length = input.value.length;

    count.innerText = "Characters: " + length;

    if (length > 40) {
        count.style.color = "red";
    }
    else {
        count.style.color = "black";
    }

});

