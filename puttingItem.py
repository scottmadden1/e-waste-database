import boto3

dynamodb = boto3.resource(
    "dynamodb",
    region_name="ap-southeast-2"   # e.g., Sydney — change to your region
)
table = dynamodb.Table('e-waste-database')
locations = {
    "North Melbourne Library": "66 Errol Street, North Melbourne",
    "Boyd Community Hub": "207 City Road, Southbank",
    "Dynon Road Waste and Recycling Centre": "437 Dynon Road, West Melbourne",
    "East Melbourne Library": "22 George Street, East Melbourne",
    "Kathleen Syme Library and Community Centre": "251 Faraday Street, Carlton",
    "Kensington Town Hall": "30–34 Bellair Street, Kensington",
    "Library at The Dock": "107 Victoria Harbour Promenade"
}
table.put_item(
    Item={
        'name': 'toy car',         # Primary key
        'size': 'small',
        'lottery entries': 5,
        'location': locations,  # New "column"
    }
)
