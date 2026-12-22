#include "script_component.hpp"

class CfgPatches {
    class ADDON {
        author = AUTHOR;
        authors[] = {"Fisher", "Andx"};
        url = ECSTRING(main,url);
        name = COMPONENT_NAME;
        requiredVersion = REQUIRED_VERSION;
        requiredAddons[] = {
            "cfr_main",
            "cfr_common",
            "cfr_items"
        };
        units[] = {};
        weapons[] = {};
        magazines[] = {
            QGVAR(Desert_CreamStick),
            QGVAR(Europe_CreamStick),
            QGVAR(Snow_CreamStick),
            QGVAR(Tropical_CreamStick)
        };
        VERSION_CONFIG;
    };
};

#include "CfgFaces.hpp"
#include "CfgCamo.hpp"
#include "CfgMagazines.hpp"
#include "CfgVehicles.hpp"
