import json

import samsara

from samsarafnregion import get_region
from samsarafnsecrets import get_secrets


def main(event, _):
    trigger_source = event["SamsaraFunctionTriggerSource"]
    if trigger_source != "activity":
        raise ValueError(
            f"Trigger source {trigger_source} is not supported, run this Function as an Automation step"
        )

    # Keys added by the Automation for every run.
    automation_id = event.get("automationConfigId")
    incident_time_ms = event.get("automationIncidentTime")

    # The raw trigger arrives as a JSON string, so parse it before use.
    trigger_data = json.loads(event.get("_triggerData") or "{}")
    print(
        {
            "automationId": automation_id,
            "incidentTimeMs": incident_time_ms,
            "triggerData": trigger_data,
        }
    )

    # Inputs mapped in the Automation step (e.g. "Trigger Asset" named "assetId").
    # Not every trigger exposes an asset, so never index the event directly.
    asset_id = event.get("assetId")
    if not asset_id:
        print("No assetId input mapped for this trigger, skipping vehicle lookup")
        return {"vehicleName": "", "vehicleVin": ""}

    vehicle = get_client().vehicles.get(id=asset_id).data
    print({"vehicle": {"id": vehicle.id, "name": vehicle.name, "vin": vehicle.vin}})

    # Keys of the returned object become step outputs when declared under
    # "Outputs" in the Automation step, so later steps can use them.
    return {"vehicleName": vehicle.name or "", "vehicleVin": vehicle.vin or ""}


def get_client() -> samsara.Samsara:
    # The runtime provides the bare SDK; load the token from the Function secrets and pass it in.
    return samsara.Samsara(
        token=get_secrets()["SAMSARA_API_TOKEN"],
        base_url=get_region().to_api_url(),
    )
