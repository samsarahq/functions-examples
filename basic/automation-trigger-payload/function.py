import json

import requests
from samsarafnregion import get_region
from samsarafnsecrets import get_secrets


def main(event, _):
    trigger_source = event["SamsaraFunctionTriggerSource"]
    if trigger_source != "activity":
        print(
            f"Trigger source {trigger_source} is not supported in this Function, skipping execution"
        )
        return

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

    vehicle = get_vehicle(asset_id)
    print(
        {
            "vehicle": {
                key: vehicle.get(key) for key in ["id", "name", "vin", "licensePlate"]
            }
        }
    )

    # Keys of the returned object become step outputs when declared under
    # "Outputs" in the Automation step, so later steps can use them.
    return {
        "vehicleName": vehicle.get("name", ""),
        "vehicleVin": vehicle.get("vin", ""),
    }


def get_vehicle(vehicle_id: str) -> dict:
    response = requests.get(
        f"{get_region().to_api_url()}/fleet/vehicles/{vehicle_id}",
        headers={"Authorization": f"Bearer {get_secrets()['SAMSARA_API_TOKEN']}"},
        timeout=10,
    )
    response.raise_for_status()
    return response.json()["data"]
