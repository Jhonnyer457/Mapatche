group = "io.github.jhonnyer457.mapatche"

patches {
    about {
        name = "Mapatche"
        description = "Mapatche: recopilación de parches Morphe con sus créditos. Por ahora: branding de Spotify para Revera."
        source = "https://github.com/Jhonnyer457/Mapatche"
        author = "Jhonnyer457"
        contact = "https://github.com/Jhonnyer457/Mapatche/issues"
        website = "https://github.com/Jhonnyer457/Mapatche"
        license = "GPLv3"
    }
}

// Separate configuration so gson is available at runtime for the
// generatePatchesList task but never bundled into the APK.
val patchListGeneratorClasspath = configurations.create("patchListGeneratorClasspath")

dependencies {
    compileOnly(libs.gson)
    patchListGeneratorClasspath(libs.gson)
}

tasks {
    register<JavaExec>("generatePatchesList") {
        description = "Build patch with patch list"
        dependsOn(build)
        classpath = sourceSets["main"].runtimeClasspath + patchListGeneratorClasspath
        mainClass.set("util.PatchListGeneratorKt")
    }
}
