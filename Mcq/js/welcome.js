function login(){
            let a = document.getElementById("username").value.trim();
            let err = document.getElementById("Err");
            if(a === ""){
                err.textContent = "Please Enter Your Name";
                return;
            }
                err.textContent = "";
                window.location.href = "category.html";
        }
        a.textContent = "";