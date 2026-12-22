// Fish Camo Cream's kits as consumable sticks, one per kit, unlocking that kit's schemes. They are
// cfr_items' facepaint sticks in every respect (12 uses, ACE_asItem; see its CfgMagazines.hpp) except
// for the art. Their icons come from Fish Camo Cream, which is why they live here and not in
// cfr_items: everything derived from Fish stays in this APL-SA addon.
class CfgMagazines {
    class EGVAR(items,US_FacepaintStick);

    class GVAR(Desert_CreamStick): EGVAR(items,US_FacepaintStick) {
        displayName = CSTRING(Desert_CreamStick_DisplayName);
        descriptionShort = CSTRING(Desert_CreamStick_descriptionShort);
        picture = QPATHTOF(data\UI\gear_Desert_Cream.paa);
    };
    class GVAR(Europe_CreamStick): EGVAR(items,US_FacepaintStick) {
        displayName = CSTRING(Europe_CreamStick_DisplayName);
        descriptionShort = CSTRING(Europe_CreamStick_descriptionShort);
        picture = QPATHTOF(data\UI\gear_Europe_Cream.paa);
    };
    class GVAR(Snow_CreamStick): EGVAR(items,US_FacepaintStick) {
        displayName = CSTRING(Snow_CreamStick_DisplayName);
        descriptionShort = CSTRING(Snow_CreamStick_descriptionShort);
        picture = QPATHTOF(data\UI\gear_Snow_Cream.paa);
    };
    class GVAR(Tropical_CreamStick): EGVAR(items,US_FacepaintStick) {
        displayName = CSTRING(Tropical_CreamStick_DisplayName);
        descriptionShort = CSTRING(Tropical_CreamStick_descriptionShort);
        picture = QPATHTOF(data\UI\gear_Tropical_Cream.paa);
    };
};
