import Film, { type FilmSteps } from "./Film";

// Filmed by tools/lanes/shoot.cjs with FILM=toll. The parts match GANTRY, OPEN and the moment the road shrinks in src/lanes/roads.js, over 32 seconds.
const steps: FilmSteps = [
  { from: 0, to: 0.285, title: "Three lanes become seven, just to pay", body: "Everyone slows down, stops, pays, then squeezes back into three." },
  { from: 0.285, to: 0.4, title: "Put cameras above the road", body: "They read your number plate while you drive. The bill goes to your account." },
  { from: 0.4, to: 0.592, title: "Now nobody needs the booths", body: "The queue clears. This part is sped up." },
  { from: 0.592, to: 0.675, title: "So the road can shrink", body: "Seven lanes were only there for the queue. Three are enough." },
  { from: 0.675, to: 2, title: "And we get land back", body: "For trees, a bike lane, a place to sit. No house had to move." },
];

export default function TollFilm() {
  return (
    <Film
      dir="tolls"
      dusk={2}
      steps={steps}
      still="/img/tolls.webp"
      alt="3D model of a toll plaza. Cars queue at 14 booths, cameras go up over the road, the booths come down, the road narrows to three lanes each way, and trees and a bike lane fill the land that was freed."
    />
  );
}
