let Bollywood = document.getElementById("BollywoodHits");
        Bollywood.addEventListener("click",function(){
            localStorage.setItem("category","BollywoodHits");
            window.location.href = "quiz.html";
        });
        let Punjabi = document.getElementById("PunjabiBeats");
        Punjabi.addEventListener("click",function(){
            localStorage.setItem("category","PunjabiBeats");
            window.location.href = "quiz.html";
        });
        let Romantic = document.getElementById("RomanticSongs");
        Romantic.addEventListener("click",function(){
            localStorage.setItem("category","RomanticSongs");
            window.location.href = "quiz.html";
        });