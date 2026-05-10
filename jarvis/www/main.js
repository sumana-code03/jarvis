$(document).ready(function () {
    
    $('.text').textillate({
        loop: true,
        sync: true,
        in:{
            effect: "bounceIn",
        },
        out: {
            effect: "bounceOut",
        },
    })

    //siri configuration
    var siriWave = new SiriWave({
        container: document.getElementById("siri-container"),
        width: 1000,
        height: 300,
        style: "ios9",
        amplitude: "1",
        speed: "0.30",
        autostart: true
    });

    // siri message animation — NOT looping, only plays when triggered
    $('.siri-message').textillate({
        loop: false,
        sync: true,
        in:{
            effect: "fadeInUp",
            sync: true
        },
        out: {
            effect: "fadeOutUp",
            sync: true
        },
    });

    // Mic button click event — NO intro sound, just listen for commands
    $("#MicBtn").click(function () { 
        $("#oval").attr("hidden", true);
        $("#SiriWave").attr("hidden", false);
        eel.allCommands()()
    });

});