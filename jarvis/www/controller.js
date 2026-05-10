$(document).ready(function () {
    
    // Display Speak Message — update the siri message text and animate
    eel.expose(DisplayMessage)
    function DisplayMessage(message) {
        $(".siri-message").html(message);
        $('.siri-message').textillate('start');
    }

    // Display hood — go back to main screen
    eel.expose(ShowHood)
    function ShowHood() {
        $("#oval").attr("hidden", false);
        $("#SiriWave").attr("hidden", true);
    }

});
