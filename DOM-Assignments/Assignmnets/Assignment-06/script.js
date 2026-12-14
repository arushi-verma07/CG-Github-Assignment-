let box=document.getElementById("box")

document.addEventListener("keydown", function(event){
    if (event.code==="Space"){
        let color = "#" + Math.floor(Math.random() * 16777215).toString(16);
        box.style.backgroundColor = color; 
    }
})


// let box=document.getElementsById("box");

// document.addEventListener("keydown", function(){
//     let a = Math.random()*256
//     let b = Math.random()*256
//     let c = Math.random()*256
    
//     box.style.backgroundColor = `rgb(${a},${b},${c})`
// })