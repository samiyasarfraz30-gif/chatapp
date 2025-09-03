CheckLoginAPI()
const roomid = localStorage.getItem('room_id')
if(!roomid){
    alert("No room is selected");
    window.location.href = 'index.html';
}
async function LoadMessage(){
    try{
        const res = await fetch(`http://127.0.0.1:8000/getmessage/${roomid}/`,{
            credentials : "include"
        });
        if(!res.ok) return;
        const data = await res.json()
        let html = "";
        data.forEach(msg => {
            // console.log(msg.sender_username)
            // console.log(msg.text)
            html += `<p><b>${msg.sender_username}</b>: ${msg.text}</p>`;

        });
        document.getElementById('messages').innerHTML = html;

    }catch(error){
        console.error("Error in loading messages:", error);
    }
}

async function PostMessage(){
    document.getElementById('messageform').addEventListener('submit', async function(e){
        e.preventDefault();
        const message = document.getElementById('messagetext').value; 

        const csrftoken = getCookie('csrftoken');
        try{
            const res = await fetch(`http://127.0.0.1:8000/sendmessage/`, {
            method: "POST",
            credentials: "include",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken" : csrftoken
            },
            body: JSON.stringify({
                "room_id" : roomid ,
                "text" : message
            })
        });
        if(res.ok){
            document.getElementById('messagetext').innerHTML = "";  

        LoadMessage(); 
        }
        }
        catch(error){
            alert("Something went wrong while posting message.");
        }
    }
    )
}
PostMessage()



setInterval(LoadMessage, 2000)






// SECOND

// document.addEventListener("DOMContentLoaded", function () {
//   const form = document.getElementById("messageform");
//   const input = document.getElementById("messagetext");
//   const messagesDiv = document.getElementById("messages");

//   // jab form submit ho
//   form.addEventListener("submit", function (e) {
//     e.preventDefault(); // refresh stop

//     const text = input.value.trim();
//     if (text === "") return;

//     // message add karo messagesDiv me
//     const msgElement = document.createElement("p");
//     msgElement.classList.add("my-message"); // apne message ka style
//     msgElement.innerHTML = `<b>You</b><br>${text}`;

//     messagesDiv.appendChild(msgElement);

//     // scroll neeche le aao
//     messagesDiv.scrollTop = messagesDiv.scrollHeight;

//     // input clear karo
//     input.value = "";

//     // agar backend pe bhi send karna hai to yahan fetch likh do
//     /*
//     fetch("http://127.0.0.1:8000/postmessage/...", {
//       method: "POST",
//       headers: {"Content-Type": "application/json"},
//       body: JSON.stringify({ text })
//     });
//     */
//   });
// });









// const roomid = localStorage.getItem('room_id');
// if (!roomid) {
//     alert("No room is selected");
//     window.location.href = 'index.html';
// }

// async function LoadMessage() {
//     try {
//         const res = await fetch(`http://127.0.0.1:8000/getmessage/${roomid}/`, {
//             credentials: "include"
//         });

//         if (!res.ok) return;
//         const data = await res.json();

//         let html = "";
//         data.forEach(msg => {
//             let msgClass = msg.is_self ? "my-message" : "other-message";
//             html += `<p class="${msgClass}"><b>${msg.sender_username}</b>: ${msg.text}</p>`;
//         });

//         document.getElementById('messages').innerHTML = html;

//     } catch (error) {
//         console.error("Error in loading messages:", error);
//     }
// }

// async function PostMessage() {
//     document.getElementById('messageform').addEventListener('submit', async function (e) {
//         e.preventDefault();
//         const messageInput = document.getElementById('messagetext');
//         const message = messageInput.value.trim();

//         if (!message) return;

//         const csrftoken = getCookie('csrftoken');
//         try {
//             const res = await fetch(`http://127.0.0.1:8000/sendmessage/`, {
//                 method: "POST",
//                 credentials: "include",
//                 headers: {
//                     "Content-Type": "application/json",
//                     "X-CSRFToken": csrftoken
//                 },
//                 body: JSON.stringify({
//                     "room_id": roomid,
//                     "text": message
//                 })
//             });

//             if (res.ok) {
//                 messageInput.value = "";  // ✅ input clear
//                 LoadMessage();            // ✅ refresh messages
//             }
//         } catch (error) {
//             alert("Something went wrong while posting message.");
//         }
//     });
// }
// PostMessage();

// setInterval(LoadMessage, 2000);

// // Helper function for CSRF
// function getCookie(name) {
//     let cookieValue = null;
//     if (document.cookie && document.cookie !== "") {
//         const cookies = document.cookie.split(";");
//         for (let cookie of cookies) {
//             cookie = cookie.trim();
//             if (cookie.startsWith(name + "=")) {
//                 cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
//                 break;
//             }
//         }
//     }
//     return cookieValue;
// }
