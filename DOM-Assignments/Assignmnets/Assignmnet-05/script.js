let form=document.getElementById("form")
let name=document.getElementById("name")
let message=document.getElementById("message");

form.addEventListener("submit",function(event){
     event.preventDefault();
     message.innerHTML = `form submitted: ${a}`

     name.value = ""; 
})