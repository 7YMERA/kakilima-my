import Film, { type FilmSteps } from "./Film";

// Filmed by tools/lanes/shoot.cjs from src/lanes/film.js. The parts match LANES, FILL, CREW and RAIL there, over 38 seconds.
const steps: FilmSteps = [
  { from: 0, to: 0.126, title: "Two lanes each way, and it’s jammed", body: "Everyone agrees something has to be done." },
  { from: 0.126, to: 0.225, title: "“Just one more lane, believe me”", body: "A row of trees goes, a lane goes in, and it moves faster." },
  { from: 0.225, to: 0.342, title: "Then the yellow cars turn up", body: "Driving got easier, so more people drove. That’s induced demand." },
  { from: 0.342, to: 0.645, title: "“OK, two more. Promise”", body: "Two more rows of trees go. Now it’s five lanes each way, and the new cars keep coming to fill them." },
  { from: 0.645, to: 0.752, title: "And all of it needs fixing, forever", body: "Potholes, street lights, traffic lights, drains and wiring. Every lane you add joins the bill." },
  { from: 0.752, to: 2, title: "Now give people a way out", body: "The jam is still there. But now you don’t have to sit in it." },
];

export default function OneMoreLane() {
  return (
    <Film
      dir="one-more-lane"
      dusk={0.64}
      steps={steps}
      still="/img/one-more-lane.webp"
      alt="3D model of a road that grows from two lanes each way to five. Each time, the trees go and the new lane fills with cars. At night a crew repairs it, and trains run past on a line beside the road."
    />
  );
}
