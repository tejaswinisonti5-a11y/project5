const passwordInput = document.getElementById("password");

passwordInput.addEventListener("input", function(){

    let password = passwordInput.value;


    fetch("/check", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            password: password
        })

    })


    .then(response => response.json())

    .then(data => {


        document.getElementById("strength-text").innerHTML =
        "Password Strength: " + data.strength;


        let bar = document.getElementById("strength-bar");


        let percentage = data.score * 12;
          if(percentage > 100){
              percentage = 100;
}

bar.style.width = percentage + "%";


        document.getElementById("percentage").innerHTML =
        "Strength: " + percentage + "%";
        

        if(data.strength === "Very Weak"){
            bar.style.background = "red";
        }

        else if(data.strength === "Weak"){
            bar.style.background = "orange";
        }

        else if(data.strength === "Medium"){
            bar.style.background = "yellow";
        }

        else {
            bar.style.background = "green";
        }



        let list = document.getElementById("suggestions");

        list.innerHTML = "";


        data.suggestions.forEach(function(item){

            let li = document.createElement("li");

            li.innerHTML = item;

            list.appendChild(li);

        });


    });


});



function togglePassword(){

    let input = document.getElementById("password");


    if(input.type === "password"){

        input.type = "text";

    }

    else{

        input.type = "password";

    }

}