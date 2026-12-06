// Pixel2000 panel: one floating pill at the bottom of each screen, as on
// the showcase site. Applied only when "Use desktop layout from theme" is
// ticked in System Settings > Global Theme.
var screens = screenCount;
for (var s = 0; s < screens; s++) {
    var panel = new Panel;
    panel.screen = s;
    panel.location = "bottom";
    panel.height = 44;
    try { panel.floating = true; } catch (e) {}
    try { panel.lengthMode = "fit"; } catch (e) {}
    panel.alignment = "center";

    var kickoff = panel.addWidget("org.kde.plasma.kickoff");
    kickoff.currentConfigGroup = ["General"];
    kickoff.writeConfig("icon", "start-here-kde");

    panel.addWidget("org.kde.plasma.icontasks");
    panel.addWidget("org.kde.plasma.marginsseparator");
    if (s === 0) panel.addWidget("org.kde.plasma.systemtray");
    panel.addWidget("org.kde.plasma.digitalclock");
    panel.addWidget("org.kde.plasma.showdesktop");
}

var desktops = desktopsForActivity(currentActivity());
for (var j = 0; j < desktops.length; j++) {
    desktops[j].wallpaperPlugin = "org.kde.image";
}
