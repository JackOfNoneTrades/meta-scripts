"""Shared constants for the lwjgl3ify and Cleanroom profiles.

Ported from https://github.com/AngelicIndustries/multi3ify (commit 6c8799c).
Copyright 2026 jack (JackOfNoneTrades), MS-PL.
"""
from os.path import join

BASE_DIR = "multi3ify"
LWJGL3IFY_DIR = join(BASE_DIR, "lwjgl3ify")
CLEANROOM_DIR = join(BASE_DIR, "cleanroom")
UNIMIXINS_DIR = join(BASE_DIR, "unimixins")
LITELOADERLOADER_DIR = join(BASE_DIR, "liteloaderloader")

# lwjgl3ify (Minecraft 1.7.10)
LWJGL3IFY_UID = "io.github.jackofnonetrades.lwjgl3ify"
LWJGL3IFY_MC_VERSION = "1.7.10-lwjgl3ify"
LWJGL3IFY_GAME_VERSION = "1.7.10"
LWJGL3IFY_RELEASES_API = "https://api.github.com/repos/GTNewHorizons/lwjgl3ify/releases"
LWJGL3IFY_MINIMUM = "3.0.0"
LWJGL3IFY_PATCH_UIDS = {"net.minecraft", "net.minecraftforge", "org.lwjgl3",
                        "me.eigenraven.lwjgl3ify.forgepatches", "me.eigenraven.lwjgl3ify.launchargs"}

# The helper installs the selected lwjgl3ify mod, UniMixins and, when the
# LiteLoader component asks for them, LiteLoader and LiteloaderLoader into mods/
# before handing off to RetroFuturaBootstrap. Its source is
# static/multi3ify/Bootstrap.java; the jar is the one multi3ify publishes.
BOOTSTRAP_CLASS = "io.github.jackofnonetrades.multi3ify.Bootstrap"
BOOTSTRAP_VERSION = "e8a5eb921d3a2497"
BOOTSTRAP_GROUP_PATH = "io/github/jackofnonetrades/multi3ify-bootstrap"
BOOTSTRAP_MAVEN_DIR = "maven"

# Mods the helper installs. Every lwjgl3ify version uses the newest stable
# UniMixins combined jar.
UNIMIXINS_RELEASES_API = "https://api.github.com/repos/LegacyModdingMC/UniMixins/releases"
UNIMIXINS_PLUGIN = "io.github.legacymoddingmc.unimixins.all.AllCore"
LITELOADERLOADER_RELEASES_API = "https://api.github.com/repos/Midnight145/LiteloaderLoader/releases"
LITELOADERLOADER_PLUGIN = "com.midnight.liteloaderloader.core.LiteloaderLoader"

# lwjgl3ify needs LiteLoader as a mod run by LiteloaderLoader, not as the usual
# launcher component, so this LiteLoader version only configures the helper.
# New instances get it through its own Minecraft version, because the new
# instance dialog only lists loaders whose parent is the selected version's id.
LITELOADER_UID = "com.mumfrey.liteloader"
LITELOADER_VERSION = "1.7.10_04-lwjgl3ify"
LITELOADER_MC_VERSION = "1.7.10-lwjgl3ify-liteloader"
# LiteLoader for 1.7.10 has not changed since 2014; the helper checks the hash.
LITELOADER_URL = "https://dl.liteloader.com/versions/com/mumfrey/liteloader/1.7.10_04/liteloader-1.7.10_04.jar"
LITELOADER_SHA256 = "a30e91e7abfcf482fd740893a207e2e00eb6a24d3909bfa2939a13b3c1703b7b"

# Cleanroom (Minecraft 1.12.2)
CLEANROOM_UID = "io.github.jackofnonetrades.cleanroom"
CLEANROOM_MC_VERSION = "1.12.2-cleanroom"
CLEANROOM_GAME_VERSION = "1.12.2"
CLEANROOM_BRIDGE_VERSION = "1.12.2-cleanroom-latest"
CLEANROOM_MAIN_CLASS = "top.outlands.foundation.boot.Foundation"
CLEANROOM_RELEASES_API = "https://api.github.com/repos/CleanroomMC/Cleanroom/releases"
CLEANROOM_MINIMUM = "0.6.13-alpha"
CLEANROOM_JAVA_NAMES = {25: "java-runtime-epsilon"}
CLEANROOM_LWJGL2_LIBRARIES = {
    "net.java.jinput:jinput", "net.java.jinput:jinput-platform", "net.java.jutils:jutils",
    "org.lwjgl.lwjgl:lwjgl", "org.lwjgl.lwjgl:lwjgl-platform", "org.lwjgl.lwjgl:lwjgl_util",
}

PATCH_FIELDS = {
    "formatVersion", "uid", "version", "name", "order", "releaseTime", "type", "volatile",
    "requires", "conflicts", "libraries", "+jvmArgs", "+tweakers", "+traits", "mainClass",
    "compatibleJavaMajors", "compatibleJavaName", "mainJar", "minecraftArguments", "assetIndex",
}
