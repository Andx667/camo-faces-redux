// The consumable facepaint: each stick is a magazine whose rounds are its uses (the same trick KAT
// Advanced Medical's Penthrox inhaler uses), so 12 rounds = 12 applications. ACE_asItem makes ACE's
// arsenal and inventory treat it as an ordinary item rather than ammunition; ACE's own
// adjustMagazineAmmo spends a use and deletes the stick once it is empty (see cfr_common's
// fnc_useFacepaint). The CfgWeapons facepaint items are kept as unlimited legacy versions.
class CfgMagazines {
    class CA_Magazine;

    class GVAR(US_FacepaintStick): CA_Magazine {
        author = AUTHOR;
        scope = 2;
        displayName = CSTRING(US_FacepaintStick_DisplayName);
        descriptionShort = CSTRING(US_FacepaintStick_descriptionShort);
        FACEPAINT_ART(US);

        ammo = "";
        count = 12;
        initSpeed = 0;
        tracersEvery = 0;
        lastRoundsTracer = 0;
        mass = 1;
        ACE_asItem = 1;
    };
    class GVAR(Serbian_FacepaintStick): GVAR(US_FacepaintStick) {
        displayName = CSTRING(Serbian_FacepaintStick_DisplayName);
        descriptionShort = CSTRING(Serbian_FacepaintStick_descriptionShort);
        FACEPAINT_ART(SERBIAN);
    };
    class GVAR(BW_FacepaintStick): GVAR(US_FacepaintStick) {
        displayName = CSTRING(BW_FacepaintStick_DisplayName);
        descriptionShort = CSTRING(BW_FacepaintStick_descriptionShort);
        FACEPAINT_ART(BW);
    };
    // reuses the BW model/icon as a placeholder, like the SnowStripes_Facepaint item it replaces.
    // scope 1 until the SnowStripes scheme is finished (see cfr_common's CfgCamo.hpp)
    class GVAR(SnowStripes_FacepaintStick): GVAR(US_FacepaintStick) {
        scope = 1;
        displayName = CSTRING(SnowStripes_FacepaintStick_DisplayName);
        descriptionShort = CSTRING(SnowStripes_FacepaintStick_descriptionShort);
        FACEPAINT_ART(BW);
    };
    // Fish Camo Cream's kits as sticks, unlocking the cfr_cream schemes. Fisher's inventory icons;
    // the model is the US stick's for now (Fish's kit models carry ~18 MB of textures each)
    class GVAR(Desert_CreamStick): GVAR(US_FacepaintStick) {
        displayName = CSTRING(Desert_CreamStick_DisplayName);
        descriptionShort = CSTRING(Desert_CreamStick_descriptionShort);
        picture = QPATHTOF(data\UI\gear_Desert_Cream.paa);
    };
    class GVAR(Europe_CreamStick): GVAR(US_FacepaintStick) {
        displayName = CSTRING(Europe_CreamStick_DisplayName);
        descriptionShort = CSTRING(Europe_CreamStick_descriptionShort);
        picture = QPATHTOF(data\UI\gear_Europe_Cream.paa);
    };
    class GVAR(Snow_CreamStick): GVAR(US_FacepaintStick) {
        displayName = CSTRING(Snow_CreamStick_DisplayName);
        descriptionShort = CSTRING(Snow_CreamStick_descriptionShort);
        picture = QPATHTOF(data\UI\gear_Snow_Cream.paa);
    };
    class GVAR(Tropical_CreamStick): GVAR(US_FacepaintStick) {
        displayName = CSTRING(Tropical_CreamStick_DisplayName);
        descriptionShort = CSTRING(Tropical_CreamStick_descriptionShort);
        picture = QPATHTOF(data\UI\gear_Tropical_Cream.paa);
    };
};
