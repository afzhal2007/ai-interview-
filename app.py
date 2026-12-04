
if "afxx_intro_played" not in st.session_state:
    st.session_state.afxx_intro_played = False

if not st.session_state.afxx_intro_played:
    st.html("""
    <style>
    #afxx-intro {
        position: fixed;
        inset: 0;
        z-index: 999999;
        background: #030806;
        display: flex;
        align-items: center;
        justify-content: center;
        perspective: 1400px;
        animation: sceneOut 1s ease 4s forwards;
    }

    .afxx-door {
        position: absolute;
        top: 0;
        height: 100%;
        width: 50%;
        background: linear-gradient(110deg,#101b16,#263b30,#080e0b);
        border: 2px solid #426b52;
        box-shadow: inset 0 0 35px #000;
        z-index: 3;
    }

    .afxx-left {
        left: 0;
        transform-origin: left center;
        animation: openLeft 1.8s cubic-bezier(.7,0,.2,1) 0.8s forwards;
    }

    .afxx-right {
        right: 0;
        transform-origin: right center;
        animation: openRight 1.8s cubic-bezier(.7,0,.2,1) 0.8s forwards;
    }

    .afxx-door::after {
        content: "";
        position: absolute;
        top: 50%;
        right: 25px;
        width: 9px;
        height: 65px;
        border-radius: 8px;
        background: #62b98b;
        box-shadow: 0 0 12px #62b98b;
    }

    .afxx-right::after {
        left: 25px;
    }

    .afxx-welcome {
        text-align: center;
        color: #55d99b;
        font-family: Arial, sans-serif;
        font-size: clamp(24px,5vw,55px);
        font-weight: 900;
        letter-spacing: 4px;
        text-shadow: 0 0 15px #36d69a;
        opacity: 0;
        animation: reveal 1s ease 2.2s forwards;
    }

    .afxx-welcome small {
        display: block;
        font-size: 14px;
        letter-spacing: 6px;
        margin-top: 20px;
    }

    @keyframes openLeft {
        to { transform: rotateY(-105deg); }
    }

    @keyframes openRight {
        to { transform: rotateY(105deg); }
    }

    @keyframes reveal {
        to {
            opacity: 1;
            transform: scale(1);
        }
        from {
            opacity: 0;
            transform: scale(.7);
        }
    }

    @keyframes sceneOut {
        to {
            opacity: 0;
            visibility: hidden;
            pointer-events: none;
        }
    }
    </style>

    <div id="afxx-intro">
        <div class="afxx-welcome">
            WELCOME TO<br>
            AFXX TECHNICAL WORLD
            <small>ACCESS GRANTED • SYSTEM ONLINE</small>
        </div>
        <div class="afxx-door afxx-left"></div>
        <div class="afxx-door afxx-right"></div>
    </div>

    <script>
    setTimeout(() => {
        document.getElementById("afxx-intro")?.remove();
    }, 5100);
    </script>
    """, unsafe_allow_javascript=True)

    st.session_state.afxx_intro_played = True
