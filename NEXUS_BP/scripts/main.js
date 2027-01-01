import { world, system } from "@minecraft/server";
import { ActionFormData } from "@minecraft/server-ui";

/*
 * NEXUS CLIENT 0.2.1
 * Stable-API-first mobile add-on foundation.
 * Open the menu with: /scriptevent nexus:menu
 */

const MODULES = {
  hud: true,
  coordinates: true,
  dimension: true,
  clock: false,
  pvpInfo: true,
  performance: false
};

const LABELS = {
  hud: "HUD",
  coordinates: "Coordinates",
  dimension: "Dimension",
  clock: "World time",
  pvpInfo: "PvP information",
  performance: "Performance tips"
};

function safeText(value) {
  return String(value ?? "").replace(/§[0-9a-fk-or]/gi, "");
}

function formatClock(ticks) {
  const totalMinutes = Math.floor(Number(ticks) / 1000 * 60);
  const hour = Math.floor((totalMinutes + 360) / 60) % 24;
  const minute = totalMinutes % 60;
  return `${String(hour).padStart(2, "0")}:${String(minute).padStart(2, "0")}`;
}

function getHudLines(player) {
  const lines = [];
  if (MODULES.coordinates) {
    const p = player.location;
    lines.push(`§fXYZ §7${Math.floor(p.x)} ${Math.floor(p.y)} ${Math.floor(p.z)}`);
  }
  if (MODULES.dimension) {
    lines.push(`§fDIM §7${safeText(player.dimension.id.replace("minecraft:", ""))}`);
  }
  if (MODULES.clock) {
    try { lines.push(`§fTIME §7${formatClock(world.getTimeOfDay())}`); } catch {}
  }
  if (MODULES.pvpInfo) {
    lines.push("§6NEXUS §8• §7PvP utilities enabled");
  }
  return lines;
}

async function showMenu(player) {
  const form = new ActionFormData()
    .title("§0NEXUS CLIENT")
    .body("§7MODULAR CONTROL CENTER\\n§8Toggle each module independently.");

  for (const key of Object.keys(MODULES)) {
    const state = MODULES[key] ? "§aON" : "§cOFF";
    form.button(`${LABELS[key]}  §8[${state}§8]`);
  }
  form.button("§bAbout NEXUS");

  try {
    const result = await form.show(player);
    if (result.canceled || result.selection === undefined) return;
    const keys = Object.keys(MODULES);
    if (result.selection < keys.length) {
      const key = keys[result.selection];
      MODULES[key] = !MODULES[key];
      player.sendMessage(`§6[NEXUS] §f${LABELS[key]}: ${MODULES[key] ? "§aON" : "§cOFF"}`);
      await showMenu(player);
      return;
    }
    const about = new ActionFormData()
      .title("§0ABOUT NEXUS")
      .body("§fNEXUS CLIENT §7v0.2.1\\n\\n§7A mobile-first modular Bedrock add-on.\\n\\n§eEarly foundation build; some modules are placeholders.")
      .button("Back");
    const back = await about.show(player);
    if (!back.canceled) await showMenu(player);
  } catch {
    // The player may have closed another UI or left the world.
  }
}

world.afterEvents.scriptEventReceive.subscribe((event) => {
  if (event.id !== "nexus:menu") return;
  const player = event.sourceEntity;
  if (!player || player.typeId !== "minecraft:player") return;
  showMenu(player);
});

system.runInterval(() => {
  if (!MODULES.hud) return;
  for (const player of world.getAllPlayers()) {
    try {
      const lines = getHudLines(player);
      if (lines.length) player.onScreenDisplay.setActionBar(lines.join("  §8|  "));
    } catch {}
  }
}, 10);

world.afterEvents.playerSpawn.subscribe((event) => {
  if (!event.initialSpawn) return;
  system.runTimeout(() => {
    try {
      event.player.sendMessage("§6NEXUS CLIENT §7loaded. Open the module menu with §f/scriptevent nexus:menu§7.");
    } catch {}
  }, 30);
});
