let totalquestion = localStorage.getItem("TotalQue")
        let correctAns = localStorage.getItem("score")
        let playbtn = document.getElementById("replay");
        playbtn.addEventListener("click",function(){
            window.location.href = "index.html";
        });

        let totalQue = document.getElementById("totalnum");
        totalQue.textContent = totalquestion;

        let totalCorrect = document.getElementById("correctnum");
        totalCorrect.textContent = correctAns;
        
        let wrong = totalquestion-correctAns;
        let totalWrong = document.getElementById("wrongnum")
        totalWrong.textContent = wrong;

        let per = (correctAns*100/totalquestion);
        let percentage = document.getElementById("percentnum");
        percentage.textContent = per.toFixed(2) + "%";