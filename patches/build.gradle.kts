group = "io.github.jhonnyer457.raveramorphe"

patches {
    about {
        name = "Ravera Morphe"
        description = "Parches de la comunidad para Revera: branding de Spotify (nombre e iconos)."
        source = "https://github.com/Jhonnyer457/Ravera-Morphe"
        author = "Jhonnyer457"
        contact = "https://github.com/Jhonnyer457/Ravera-Morphe/issues"
        website = "https://github.com/Jhonnyer457/Ravera-Morphe"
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
