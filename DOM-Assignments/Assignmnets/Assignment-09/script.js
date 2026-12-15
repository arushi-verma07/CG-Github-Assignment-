let quotes =[
    {
        quote: "Believe in yourself",
        author: "Unknown"
    },
    {
        quote: "Never give up",
        author: "Winston Churchill"
    },
    {
        quote: "Dream big and work hard",
        author: "Unknown"
    },
    {
        quote: "Knowledge is power",
        author: "Francis Bacon"
    },
    {
        quote: "Time is money",
        author: "Benjamin Franklin"
    },
    {
        quote: "Time is money",
        author: "Benjamin Franklin"
    },
    {
        quote: "Believe in yourself",
        author: "Unknown"
    },
    {
        quote: "Never give up",
        author: "Winston Churchill"
    },
    {
        quote: "Knowledge is power",
        author: "Francis Bacon"
    },
    {
        quote: "Dream big and work hard",
        author: "Unknown"
    },
    {
        quote: "Practice makes perfect",
        author: "Unknown"
    },
    {
        quote: "Actions speak louder than words",
        author: "Unknown"
    },
    {
        quote: "Stay hungry, stay foolish",
        author: "Steve Jobs"
    },
    {
        quote: "Honesty is the best policy",
        author: "Benjamin Franklin"
    },
    {
        quote: "Failure is the key to success",
        author: "Unknown"
    },
    {
        quote: "Every day is a new beginning",
        author: "Unknown"
    },
    {
        quote: "Work hard in silence",
        author: "Frank Ocean"
    },
    {
        quote: "Be the change you wish to see in the world",
        author: "Mahatma Gandhi"
    },
    {
        quote: "Learning never exhausts the mind",
        author: "Leonardo da Vinci"
    },
    {
        quote: "Great things take time",
        author: "Unknown"
    },
    {
        quote: "Do what you love",
        author: "Unknown"
    },
    {
        quote: "Success starts with self-belief",
        author: "Unknown"
    },
    {
        quote: "Small steps lead to big results",
        author: "Unknown"
    },
    {
        quote: "Stay positive and keep moving",
        author: "Unknown"
    },
    {
        quote: "Your only limit is your mind",
        author: "Unknown"
    }
];

let quote = document.getElementById("quote");
let author = document.getElementById("author");
let btn = document.getElementById("btn");
console.log(quote)
console.log(author)

btn.addEventListener("click", function(){
    let random = Math.floor(Math.random() * quotes.length);
console.log(btn)
    quote.innerHTML = `${quotes[random].quote}`;
    
    author.innerHTML = `${quotes[random].author}`;
})