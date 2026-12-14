package com.haku.persian_delights.registry;

import com.haku.persian_delights.PersianDelights;
import net.fabricmc.fabric.api.creativetab.v1.FabricCreativeModeTab;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.Identifier;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.ItemStack;

/**
 * One creative tab, "main", iconed with saffron.
 * Translation key: {@code itemGroup.persian-delights.main}.
 */
public final class PDCreativeTabs {
	public static final CreativeModeTab MAIN = Registry.register(
			BuiltInRegistries.CREATIVE_MODE_TAB,
			Identifier.fromNamespaceAndPath(PersianDelights.MOD_ID, "main"),
			FabricCreativeModeTab.builder()
					.title(Component.translatable("itemGroup.persian-delights.main"))
					.icon(() -> new ItemStack(PDItems.SAFFRON))
					.displayItems((parameters, output) -> {
						for (var item : PDItems.ALL) {
							output.accept(item);
						}
					})
					.build()
	);

	private PDCreativeTabs() {
	}

	/** Forces class initialisation, which performs the registration above. */
	public static void init() {
	}
}
