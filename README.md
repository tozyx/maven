# Tozyx Maven

[Repository](https://tozyx.github.io/maven/) · [Action Limits](https://github.com/tozyx/ActionLimits)

GitHub Pages and Cloudflare Pages both serve `docs/` from `main` without a build step or URL rewrites. Keep unknown paths as HTTP 404.

Action Limits publishes all three artifacts via the tag workflow in its source repository. Published version directories are immutable. Do not edit generated metadata or checksums by hand.

## Action Limits dependencies

Add this to the root `build.gradle` of your Architectury add-on. The default is [GitHub Pages](https://tozyx.github.io/maven/). To use the [Cloudflare Pages mirror](https://tozyx-maven.pages.dev/), set `tozyx_maven_url=https://tozyx-maven.pages.dev/` in `gradle.properties` and reload Gradle. Remove the property to switch back.

```groovy
subprojects {
    repositories {
        maven {
            url = uri(providers.gradleProperty('tozyx_maven_url').getOrElse('https://tozyx.github.io/maven/'))
            content { includeGroup 'com.tozyx.actionlimits' }
        }
    }
}
```

Add the matching line to each module’s `dependencies` block. Both platform jars include the shared code. Use `common` only for compilation. Configure the loader and Fabric API separately.

```groovy
// common/build.gradle
modCompileOnly 'com.tozyx.actionlimits:actionlimits-common-1.21.1:0.1.0'

// fabric/build.gradle
modImplementation 'com.tozyx.actionlimits:actionlimits-fabric-1.21.1:0.1.0'

// neoforge/build.gradle
modImplementation 'com.tozyx.actionlimits:actionlimits-neoforge-1.21.1:0.1.0'
```

## Directory indexes

Run `python3 generate_index.py` from the repository root after publishing artifacts and before committing. The script builds a static index at each level using relative links. It reads Git history for UTC modification dates, so CI should use a full checkout. The site icon is the 256 px Action Limits logo.
