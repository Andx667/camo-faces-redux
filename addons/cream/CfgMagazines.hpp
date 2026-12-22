// Fish Camo Cream's kits as consumable sticks, one per kit, unlocking that kit's schemes. They are
// cfr_items' facepaint sticks in every respect (12 uses, ACE_asItem; see its CfgMagazines.hpp) except
// for the art. Their icons and models come from Fish Camo Cream (imported by
// tools/import_fish_cream.py, textures scaled down to 1024), which is why they live here and not
// in cfr_items: everything derived from Fish stays in this APL-SA addon.
class CfgMagazines {
    class EGVAR(items,US_FacepaintStick);

    class GVAR(Desert_CreamStick): EGVAR(items,US_FacepaintStick) {
        displayName = CSTRING(Desert_CreamStick_DisplayName);
        descriptionShort = CSTRING(Desert_CreamStick_descriptionShort);
        picture = QPATHTOF(data\UI\gear_Desert_Cream.paa);
        model = QPATHTOF(data\sticks\Desert_Cream.p3d);
    };
    class GVAR(Europe_CreamStick): EGVAR(items,US_FacepaintStick) {
        displayName = CSTRING(Europe_CreamStick_DisplayName);
        descriptionShort = CSTRING(Europe_CreamStick_descriptionShort);
        picture = QPATHTOF(data\UI\gear_Europe_Cream.paa);
        model = QPATHTOF(data\sticks\Europe_Cream.p3d);
    };
    class GVAR(Snow_CreamStick): EGVAR(items,US_FacepaintStick) {
        displayName = CSTRING(Snow_CreamStick_DisplayName);
        descriptionShort = CSTRING(Snow_CreamStick_descriptionShort);
        picture = QPATHTOF(data\UI\gear_Snow_Cream.paa);
        model = QPATHTOF(data\sticks\Snow_Cream.p3d);
    };
    class GVAR(Tropical_CreamStick): EGVAR(items,US_FacepaintStick) {
        displayName = CSTRING(Tropical_CreamStick_DisplayName);
        descriptionShort = CSTRING(Tropical_CreamStick_descriptionShort);
        picture = QPATHTOF(data\UI\gear_Tropical_Cream.paa);
        model = QPATHTOF(data\sticks\Tropical_Cream.p3d);
    };
};
