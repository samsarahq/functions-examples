# automation-trigger-payload

| Handler       |
| ------------- |
| function.main |

---

This function shows how to read the event that an Automation sends to an inline function step, created with "Add a function" in the Automation builder. It runs when an Automation fires, parses the trigger context, and looks up the triggering vehicle with the Samsara SDK that the runtime provides. It returns the vehicle name and VIN as step outputs that later steps in the Automation can use.

Automation events differ from alert events. The trigger source is `activity`, not `alert`. A top-level `assetId` is present only when you map it as an input in the Automation step. Always read optional keys with `event.get(...)`.

On an inline step, trigger context reaches the Function only through the Inputs mapper. Inline steps do not receive a raw trigger payload. Legacy standalone "Execute Function" steps can also receive `automationIncidentTime` and a `_triggerData` JSON string; inline steps created with "Add a function" do not.

### Event Parameters

The Automation adds these parameters at runtime. You do not configure them on the Function.

| Parameter Name               | Description                                                                                              | Required |
| ---------------------------- | -------------------------------------------------------------------------------------------------------- | -------- |
| SamsaraFunctionTriggerSource | Trigger source: "activity" for Automation runs                                                           | Yes      |
| automationConfigId           | ID of the Automation that ran the Function                                                               | No       |
| assetId                      | Vehicle ID, mapped in the Automation step under Inputs (for example "Trigger Asset", named `assetId`)    | No       |

### Secrets

| Secret Name       | Description                                    |
| ----------------- | ---------------------------------------------- |
| SAMSARA_API_TOKEN | Samsara API token with the Read Vehicles scope |

### Disclaimer

Configure the Automation step as follows:

1. Pick a trigger that has an asset, for example "Asset Added to Tag".
2. Add a function step. Under Inputs, choose "Trigger Asset" and keep the name `assetId`.
3. Under Outputs, add `vehicleName` and `vehicleVin`, both of type String. Output names must match the keys of the object that the function returns.
4. Under Advanced settings, set the handler to `function.main` and add the `SAMSARA_API_TOKEN` secret.

To test it, add a vehicle to the tag that the trigger filters on.
