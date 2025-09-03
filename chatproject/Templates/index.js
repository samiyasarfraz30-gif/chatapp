async function LoadUser() {
    try{
        const res= await fetch('http://127.0.0.1:8000/getallusers/' , {
            credentials : "include"
        });
        
        if (!res.ok){
            alert("Failed to fetch Users");
            return;
        }
        const data = await res.json();
        let html = "";
        data.forEach(user => {
            html += `<p style="cursor:pointer; color:blue;" onclick="createroom(${user.id})">${user.username}</p>`;
        });

        document.getElementById('users').innerHTML = html;
    } catch (error) {
        console.error("Error fetching users:", error);
    }
}
async function createroom(UserId) {
    const csrftoken= getCookie(`csrftoken`);
    const res= await fetch('http://127.0.0.1:8000/createroom/', {
        method : "POST",
        credentials : "include",
        headers :{
            "Content-Type" : "application/json",
            "X-CSRFToken" : csrftoken
        },
        body : JSON.stringify({
            "user_id": UserId
        })
    });

    const data = await res.json();
    console.log(data.room);
    localStorage.setItem("room_id" , JSON.stringify(data.room.id));
    // console.log(data);
    // window.localStorage.setItem({
    //     "room_id" : data.room.id
    // });
    window.location.href='message.html';
    
}


LoadUser()




// async function LoadUser() {
//     try {
//         const res = await fetch('http://127.0.0.1:8000/getallusers/', {
//             credentials: "include"
//         });

//         if (!res.ok) {
//             alert("Failed to fetch Users");
//             return;
//         }
//         const data = await res.json();
//         let html = "";
//         data.forEach(user => {
//             html += `<li class="user-item" onclick="createroom(${user.id})">${user.username}</li>`;
//         });

//         document.getElementById('users').innerHTML = html;
//     } catch (error) {
//         console.error("Error fetching users:", error);
//     }
// }

// async function createroom(UserId) {
//     const csrftoken = getCookie(`csrftoken`);
//     const res = await fetch('http://127.0.0.1:8000/createroom/', {
//         method: "POST",
//         credentials: "include",
//         headers: {
//             "Content-Type": "application/json",
//             "X-CSRFToken": csrftoken
//         },
//         body: JSON.stringify({
//             "user_id": UserId
//         })
//     });

//     const data = await res.json();
//     console.log(data.room);
//     localStorage.setItem("room_id", JSON.stringify(data.room.id));
//     window.location.href = 'message.html';
// }

// LoadUser();
