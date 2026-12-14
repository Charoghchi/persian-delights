package com.haku.persian_delights;

import com.haku.persian_delights.registry.PDCreativeTabs;
import com.haku.persian_delights.registry.PDItems;
import net.fabricmc.api.ModInitializer;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/**
 * Persian Delights — an Iranian food & craft content mod.
 *
 * <p>0.1.0a scope: seven pantry items and one creative tab. Everything else
 * (tea, hookah, dishes, orchard, home, Nowruz) comes in later milestones,
 * one green build at a time. See DESIGN.md / HANDOFF.md.</p>
 */
public final class PersianDelights implements ModInitializer {
	public static final String MOD_ID = "persian-delights";
	public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

	@Override
	public void onInitialize() {
		PDItems.init();
		PDCreativeTabs.init();
		LOGGER.info("Persian Delights 0.1.0a loaded: {} pantry items registered.", PDItems.ALL.size());
	}
}
