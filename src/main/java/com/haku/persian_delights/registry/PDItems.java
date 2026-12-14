package com.haku.persian_delights.registry;

import com.haku.persian_delights.PersianDelights;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.item.Item;

import java.util.List;

/**
 * 0.1.0a pantry groceries. Registration order is creative-tab order.
 */
public final class PDItems {
	public static final Item SAFFRON = register("saffron");
	public static final Item BARBERRY = register("barberry");
	public static final Item PISTACHIO = register("pistachio");
	public static final Item POMEGRANATE = register("pomegranate");
	public static final Item DATE = register("date");
	public static final Item ROSE_WATER = register("rose_water");
	public static final Item SUMAC = register("sumac");

	public static final List<Item> ALL = List.of(
			SAFFRON,
			BARBERRY,
			PISTACHIO,
			POMEGRANATE,
			DATE,
			ROSE_WATER,
			SUMAC
	);

	private PDItems() {
	}

	/** Forces class initialisation, which performs the registrations above. */
	public static void init() {
	}

	private static Item register(String name) {
		Identifier id = Identifier.fromNamespaceAndPath(PersianDelights.MOD_ID, name);
		ResourceKey<Item> key = ResourceKey.create(Registries.ITEM, id);
		return Registry.register(BuiltInRegistries.ITEM, key, new Item(new Item.Properties().setId(key)));
	}
}
