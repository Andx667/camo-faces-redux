# Camo Cream (`cfr_cream`)

Adds the camo creams from Fisher's [Fish Camo Cream](https://steamcommunity.com/workshop/filedetails/?id=2928596081) to Camo Faces Redux. You don't need Fish Camo Cream loaded.

There are four creams, each with its own stick:

| Cream | Stick | Variants |
| --- | --- | --- |
| Camo Cream (Desert) | `cfr_cream_Desert_CreamStick` | Regular, Dark, Half, Light |
| Camo Cream (Europe) | `cfr_cream_Europe_CreamStick` | Regular, Dark, Half, Light |
| Camo Cream (Snow) | `cfr_cream_Snow_CreamStick` | Regular, Dark, Half, Light |
| Camo Cream (Tropical) | `cfr_cream_Tropical_CreamStick` | Regular, Dark, Half, Light |

- Carry a cream stick to see its cream in the Camo Faces dialog and the ACE self-actions. Zeus can apply any of them from the ZEN menu.
- Each stick has its own model and 12 uses, like the facepaint sticks, and the Box of Facepaint carries 10 of each.
- The creams work like every other pattern: they wash off in water and wear off over time if those settings are on.
- They cover the same faces as the rest of the mod, DLC faces included if you own the DLC.

Known issue: on the four darkest faces (African 1-3 and Tanoan 1), the cream disappears while the face shows wounds, and comes back once healed.

Scheme ids for scripting (`cfr_common_fnc_setCamo`) are `Cream<Kit><Variant>`, for example `CreamDesertRegular` or `CreamSnowHalf`.

## Credits

The camo creams were made by Fisher for Fish Camo Cream and are included under its license. This part of the mod is therefore licensed under APL-SA, unlike the rest (APL-ND): see [License](../license.md).
