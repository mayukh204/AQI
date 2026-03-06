import { GoogleMap, DirectionsRenderer } from "@react-google-maps/api";

function MapComponent({ directions }) {

  return (
    <GoogleMap
      zoom={12}
      center={{ lat: 28.6139, lng: 77.2090 }}
      mapContainerStyle={{ width: "100%", height: "500px" }}
    >
      {directions && <DirectionsRenderer directions={directions} />}
    </GoogleMap>
  );
}

export default MapComponent;