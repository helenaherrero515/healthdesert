import MismatchMap from "@/components/MismatchMap";

export default function Home() {
  return (
    <main>
      <h1>Where does healthcare need exceed healthcare access?</h1>
      <p className="disclaimer">
        HealthDesert PH analytical estimate. Not an official DOH classification; decision
        support only. Every score is shown with its data confidence.
      </p>
      <MismatchMap />
    </main>
  );
}
