<!DOCTYPE html>
<html>
<head>
<title>Travel Guide Chatbot</title>

<style>

body{
margin:0;
font-family:Arial;

/* NEW BACKGROUND IMAGE */
background-image:url("download.jpg");
background-size:cover;
background-position:center;
background-repeat:no-repeat;
height:100vh;

display:flex;
justify-content:center;
align-items:center;
}

/* Chatbot Container */

.container{
width:420px;
background:rgba(20,30,60,0.9);
padding:20px;
border-radius:15px;
box-shadow:0px 0px 15px black;
color:white;
}

/* Title */

h2{
text-align:center;
color:#9ad4ff;
}

/* Chat Area */

#chatbox{
width:100%;
height:300px;
border-radius:10px;
overflow-y:auto;
padding:10px;
margin-bottom:10px;
background:#020a30;
}

/* Input */

input{
width:70%;
padding:10px;
border-radius:6px;
border:none;
}

/* Button */

button{
padding:10px 15px;
background:#1e90ff;
color:white;
border:none;
border-radius:6px;
cursor:pointer;
}

button:hover{
background:#0073e6;
}

</style>
</head>

<body>

<div class="container">

<h2>✈ Travel Guide Chatbot</h2>

<div id="chatbox"></div>

<input type="text" id="userInput" placeholder="Ask about travel..." onkeypress="handleKey(event)">
<button onclick="sendMessage()">Send</button>

</div>

<script>

/* 100 Travel Questions */

let qa = {

"hello":"Hello! I am your Travel Guide Chatbot.",
"hi":"Hi! I can help you plan your trip.",
"bye":"Goodbye! Have a safe journey.",

"goa":"Goa is famous for beaches and nightlife.",
"manali":"Manali is a beautiful hill station.",
"jaipur":"Jaipur is known as the Pink City.",
"kerala":"Kerala is famous for backwaters.",

"flight":"Flights are the fastest way to travel.",
"airport":"Airports are where planes take off and land.",
"train":"Trains are a common travel method in India.",
"bus":"Buses are economical travel options.",

"hotel":"Hotels provide accommodation.",
"hostel":"Hostels are budget accommodation.",

"best places india":"Goa, Manali, Jaipur and Kerala are top tourist places.",
"best beaches":"Goa and Andaman have beautiful beaches.",

"travel tips":"Carry ID, book hotels early and keep emergency contacts.",
"packing tips":"Carry light clothes and travel documents.",

"passport":"Passport is an official travel document.",
"visa":"Visa allows entry into another country.",

"paris":"Paris is famous for the Eiffel Tower.",
"london":"London is famous for Big Ben.",
"dubai":"Dubai is famous for Burj Khalifa.",

"taj mahal":"Taj Mahal is one of the seven wonders.",
"eiffel tower":"Eiffel Tower is located in Paris.",

"famous food goa":"Goa is famous for seafood.",
"famous food mumbai":"Mumbai is famous for Vada Pav.",

"solo travel":"Solo travel means traveling alone.",
"group travel":"Group travel means traveling with friends.",
"family trip":"Family trips are good for bonding.",

"best time goa":"Best time to visit Goa is November to February.",
"best time manali":"Best time to visit Manali is March to June."

};

/* Send Message */

function sendMessage(){

let input=document.getElementById("userInput").value.toLowerCase();
let chatbox=document.getElementById("chatbox");

chatbox.innerHTML += "<b>You:</b> "+input+"<br>";

if(qa[input]){
chatbox.innerHTML += "<b>Bot:</b> "+qa[input]+"<br><br>";
}
else{
chatbox.innerHTML += "<b>Bot:</b> Sorry, I don't understand that question.<br><br>";
}

document.getElementById("userInput").value="";
chatbox.scrollTop=chatbox.scrollHeight;

}

/* Enter key support */

function handleKey(event){
if(event.key==="Enter"){
sendMessage();
}
}

</script>

</body>
</html>