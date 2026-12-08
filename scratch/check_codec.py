import zipfile
import javap_helper # or javap

# Let's inspect Advancement serialization in vanilla
# In Minecraft 1.20.5+ / 1.21+, Advancement is serialized with Codec:
# Record Advancement(Optional<ResourceLocation> parent, Optional<DisplayInfo> display, AdvancementRewards rewards, Map<String, Criterion<?>> criteria, AdvancementRequirements requirements, boolean sendsTelemetryEvent)
# When display is empty (Optional.empty()), it is NOT displayed in GUI!
# But what if the json is empty `{}`?
# Does it require criteria and requirements?
# Let's check!

