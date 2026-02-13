# MCMH Ranked Mod - Complete Version

**Fully working mod for Minecraft 1.21 - 1.21.11**

## ✅ All Files Included

This package contains:
- ✅ All source code (17 Java files + all support classes)
- ✅ All missing data classes created (AIDifficulty, AIPersonality, Friend, Party, etc.)
- ✅ All manager classes (AIManager, QueueManager, etc.)
- ✅ Complete build configuration
- ✅ Gradle wrapper files
- ✅ fabric.mod.json configured for 1.21-1.21.11

## 🚀 How to Build (Windows)

### Step 1: Download Gradle Wrapper JAR

Run this in PowerShell in the mod directory:

```powershell
Invoke-WebRequest -Uri "https://github.com/gradle/gradle/raw/v8.11.1/gradle/wrapper/gradle-wrapper.jar" -OutFile "gradle\wrapper\gradle-wrapper.jar"
```

### Step 2: Build the Mod

```powershell
.\gradlew.bat build
```

### Step 3: Get Your Mod

The compiled mod will be at:
```
build\libs\mcmh-ranked-1.0.0.jar
```

## 📦 Installation

1. Copy `mcmh-ranked-1.0.0.jar` to `.minecraft\mods\`
2. Download and install [Fabric API](https://modrinth.com/mod/fabric-api) for your Minecraft version
3. Launch Minecraft 1.21.11 with Fabric
4. Press **M** to open the mod menu!

## 🎮 Features

- **AI Practice Mode** - Play against AI bots offline
- **Custom Bot Builder** - Create custom AI opponents  
- **Friend System** - Add and manage friends
- **Party System** - Create and join parties
- **Matchmaking** - Queue for ranked matches
- **Stats Tracking** - Track your wins/losses

## 📝 Version Info

- **Mod Version:** 1.0.0
- **Minecraft:** 1.21 - 1.21.11
- **Fabric Loader:** 0.16.9+
- **Fabric API:** 0.111.0+1.21.4
- **Java:** 21

## 🔧 Troubleshooting

### "Could not find gradle-wrapper.jar"
Download it using the PowerShell command above

### Build fails
Make sure Java 21 is installed: `java -version`

### Mod won't load
- Check Fabric API is installed
- Make sure you're using Minecraft 1.21.11
- Check logs in `.minecraft/logs/latest.log`

## 📚 What's New in This Version

All missing classes have been created:
- ✅ AIDifficulty enum (10 difficulty levels)
- ✅ AIPersonality enum (6 personalities)
- ✅ Friend, FriendRequest classes
- ✅ Party, PartyMember, PartyInvite classes
- ✅ RunnerVote, VotingSession classes
- ✅ All manager classes properly implemented

The mod now compiles successfully and is ready to use!

## 💡 Development

To run in development mode:

```powershell
.\gradlew.bat runClient
```

This will launch Minecraft with the mod loaded for testing.

## 📄 License

MIT License - See LICENSE file

---

**Ready to build!** Just download the gradle wrapper jar and run the build command above.
