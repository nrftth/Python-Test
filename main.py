from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

PASSWORD = "13"

login_page = """
<!DOCTYPE html>
<html>
<head>
    <title>For Qiya 💖</title>
    <style>
        body{
            background: linear-gradient(135deg,#ffb6c1,#ffc0cb,#ffd1dc);
            font-family: Arial;
            height:100vh;
            display:flex;
            justify-content:center;
            align-items:center;
            overflow:hidden;
        }

        .box{
            background:white;
            padding:40px;
            border-radius:25px;
            text-align:center;
            width:320px;
            box-shadow:0 0 20px rgba(0,0,0,0.2);
            animation: float 2s infinite ease-in-out;
        }

        @keyframes float{
            0%{transform:translateY(0px);}
            50%{transform:translateY(-10px);}
            100%{transform:translateY(0px);}
        }

        h1{
            color:#ff4f81;
        }

        input{
            width:80%;
            padding:12px;
            border-radius:12px;
            border:none;
            background:#ffe4ec;
            font-size:18px;
            text-align:center;
        }

        button{
            margin-top:15px;
            padding:12px 25px;
            border:none;
            border-radius:15px;
            background:#ff4f81;
            color:white;
            font-size:16px;
            cursor:pointer;
            transition:0.3s;
        }

        button:hover{
            transform:scale(1.05);
            background:#ff2f6d;
        }

        p{
            color:#777;
        }

        .heart{
            position:absolute;
            color:white;
            font-size:20px;
            animation: fall linear infinite;
        }

        @keyframes fall{
            to{
                transform: translateY(110vh);
            }
        }
    </style>
</head>
<body>

<div class="box">
    <h1>Hi Qiya 💖</h1>
    <p>Password hint: tanggal lahir dia 🎂</p>

    <form method="POST">
        <input type="password" name="password" maxlength="2" placeholder="••">
        <br>
        <button type="submit">Masuk</button>
    </form>

    {% if error %}
    <p style="color:red;">Password salah 😭</p>
    {% endif %}
</div>

<script>
for(let i=0;i<30;i++){
    let heart=document.createElement("div");
    heart.innerHTML="💖";
    heart.className="heart";
    heart.style.left=Math.random()*100+"vw";
    heart.style.animationDuration=(Math.random()*3+2)+"s";
    heart.style.opacity=Math.random();
    document.body.appendChild(heart);
}
</script>

</body>
</html>
"""

love_page = """
<!DOCTYPE html>
<html>
<head>
    <title>Qiya ❤️ Azka</title>

    <style>
        body{
            margin:0;
            background:black;
            overflow:hidden;
            font-family:Arial;
        }

        video{
            position:fixed;
            right:0;
            bottom:0;
            min-width:100%;
            min-height:100%;
            object-fit:cover;
            opacity:0.5;
        }

        .content{
            position:absolute;
            top:50%;
            left:50%;
            transform:translate(-50%,-50%);
            text-align:center;
            color:white;
        }

        h1{
            font-size:60px;
            animation: glow 2s infinite alternate;
        }

        @keyframes glow{
            from{
                text-shadow:0 0 10px #ff4f81;
            }
            to{
                text-shadow:0 0 30px #ff4f81;
            }
        }

        p{
            font-size:22px;
        }

        .btn{
            margin-top:20px;
            display:inline-block;
            padding:15px 30px;
            border-radius:20px;
            background:#ff4f81;
            color:white;
            text-decoration:none;
            transition:0.3s;
        }

        .btn:hover{
            transform:scale(1.1);
        }
    </style>
</head>
<body>

<video autoplay muted loop>
    <source src="https://cdn.coverr.co/videos/coverr-pink-clouds-1560085772764?download=1080p" type="video/mp4">
</video>

<div class="content">
    <h1>Qiya ❤️ Azka</h1>
    <p>
        Makasih udah hadir di hidupku 🌸<br>
        Kamu itu manis bangettt 💖
    </p>

    <a class="btn" href="#">I Love You 💌</a>
</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form["password"] == PASSWORD:
            return redirect(url_for("love"))
        else:
            return render_template_string(login_page, error=True)

    return render_template_string(login_page, error=False)

@app.route("/love")
def love():
    return render_template_string(love_page)

if __name__ == "__main__":
    app.run(debug=True)
