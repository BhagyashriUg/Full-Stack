let Bollywood = document.getElementById("BollywoodHits");
        Bollywood.addEventListener("click",function(){
            localStorage.setItem("category","Bollywood");
            window.location.href = "quiz.html";
        });
        let Punjabi = document.getElementById("PunjabiBeats");
        Punjabi.addEventListener("click",function(){
            localStorage.setItem("category","Punjabi");
            window.location.href = "quiz.html";
        });
        let Romantic = document.getElementById("RomanticSongs");
        Romantic.addEventListener("click",function(){
            localStorage.setItem("category","Romantic");
            window.location.href = "quiz.html";
        });