let category = localStorage.getItem("category")?.trim();
        let SelectedCategory = document.getElementById(category+"quiz");
        if(SelectedCategory){
            SelectedCategory.style.display = "block";
            let songs = SelectedCategory.querySelectorAll(":scope>div")
            let random = Math.floor(Math.random() * songs.length);
            let SelectedSong = songs[random];
            SelectedSong.style.display = "block";
            let questions = SelectedSong.querySelectorAll(".question");
            let i = 0;
            questions[i].classList.add("active");
            let prevbtn = SelectedSong.querySelector(".prevbtn") ;
            let nxtbtn = SelectedSong.querySelector(".nxtbtn");
            let submitbtn = SelectedSong.querySelector(".submitbtn");
            prevbtn.style.display = "none";
            nxtbtn.addEventListener("click",function(){
                questions[i].classList.remove("active");
                i++;
                questions[i].classList.add("active");
                prevbtn.style.display = "inline-block";

                if(i==questions.length-1){
                    nxtbtn.style.display = "none";
                    submitbtn.style.display = "inline-block"
                }
            });
            prevbtn.addEventListener("click",function(){
                questions[i].classList.remove("active");
                i--;
                questions[i].classList.add("active");
                nxtbtn.style.display = "inline-block";
                submitbtn.style.display = "none";
                if(i==0){
                    prevbtn.style.display = "none";
                }
            });
            submitbtn.addEventListener("click",function(){
                score = 0;
                for(let i=0;i<questions.length;i++){
                    let answer = questions[i].querySelector("input:checked");
                    if(answer && answer.getAttribute("data-correct") == "true"){
                        score++;
                    }
                }
                localStorage.setItem("score",score);
                localStorage.setItem("TotalQue",questions.length);
                window.location.href = "result.html";
            });
        }