plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}
android {
    namespace = "com.alikiyak.oyunlar"
    compileSdk = 34
    defaultConfig {
        applicationId = "com.alikiyak.oyunlar"
        minSdk = 24
        targetSdk = 34
        versionCode = 1
        versionName = "1.0"
    }
    flavorDimensions += "tip"
    productFlavors {
        create("yonetici") { dimension = "tip" }
        create("oyuncu") { dimension = "tip"; applicationIdSuffix = ".oyuncu" }
    }
    signingConfigs {
        create("sabit") {
            storeFile = file("oyunlar.jks"); storePassword = "oyunlar12345"
            keyAlias = "oyunlar"; keyPassword = "oyunlar12345"
        }
    }
    buildTypes {
        getByName("release") { isMinifyEnabled = false; signingConfig = signingConfigs.getByName("sabit") }
        getByName("debug") { signingConfig = signingConfigs.getByName("sabit") }
    }
    compileOptions { sourceCompatibility = JavaVersion.VERSION_17; targetCompatibility = JavaVersion.VERSION_17 }
    kotlinOptions { jvmTarget = "17" }
    lint { checkReleaseBuilds = false; abortOnError = false }
}
