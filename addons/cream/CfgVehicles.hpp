// Stocks cfr_items' Box of Facepaint with the cream sticks too. Merges into the box's own
// TransportMagazines (cfr_items loads first, see requiredAddons), so cfr_items needs no change.
class CfgVehicles {
    class Box_NATO_Support_F;
    class EGVAR(items,box): Box_NATO_Support_F {
        class TransportMagazines {
            MACRO_ADDMAGAZINE(GVAR(Desert_CreamStick),10);
            MACRO_ADDMAGAZINE(GVAR(Europe_CreamStick),10);
            MACRO_ADDMAGAZINE(GVAR(Snow_CreamStick),10);
            MACRO_ADDMAGAZINE(GVAR(Tropical_CreamStick),10);
        };
    };
};
