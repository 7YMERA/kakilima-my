import Film, { type FilmSteps } from "./Film";

// Filmed by tools/lanes/shoot.cjs with FILM=federal. The parts match MOTO, BIKE and BUS in src/lanes/roads.js, over 36 seconds.
const steps: FilmSteps = [
  { from: 0, to: 0.205, title: "The Federal Highway today", body: "Three jammed lanes each way. Motorbikes and bicycles share one narrow strip." },
  { from: 0.205, to: 0.372, title: "A wider lane for motorbikes", body: "With lights, and a wall between them and the cars." },
  { from: 0.372, to: 0.552, title: "Bicycles get their own lane", body: "Behind a row of trees, with a footpath next to it." },
  { from: 0.552, to: 0.72, title: "And the bus lane we were promised", body: "In the middle of the road, like the 2017 plan. Buses pass the jam instead of sitting in it." },
  { from: 0.72, to: 2, title: "Same highway, more ways home", body: "The cars still have two lanes. Everyone else finally has one too." },
];

export default function FederalFilm() {
  return (
    <Film
      dir="federal-highway"
      dusk={0.7}
      steps={steps}
      still="/img/federal-highway.webp"
      alt="3D model of the Federal Highway. A wider motorbike lane goes in, then a bicycle lane behind trees, then a bus lane in the middle with a stop and a footbridge. The buildings beside it stay where they are."
    />
  );
}
