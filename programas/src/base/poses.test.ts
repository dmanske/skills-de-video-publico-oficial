import { describe, expect, it } from "vitest";
import { misturarPoses, somarPoses, suavizar, type Pose } from "./poses";

const a: Pose = { ombroE: [0, 0, 10] };
const b: Pose = { ombroE: [90, 0, 30], cabeca: [10, 0, 0], desloca: [0, 0.1, 0] };

describe("poses", () => {
  it("nas pontas devolve a própria pose", () => {
    expect(misturarPoses(a, b, 0).ombroE).toEqual([0, 0, 10]);
    expect(misturarPoses(a, b, 1)).toEqual(b);
  });
  it("no meio dá a metade do caminho, contando junta que só uma tem", () => {
    const m = misturarPoses(a, b, 0.5);
    expect(m.ombroE).toEqual([45, 0, 20]);
    expect(m.cabeca).toEqual([5, 0, 0]);
    expect(m.desloca).toEqual([0, 0.05, 0]);
  });
  it("não passa das pontas", () => {
    expect(misturarPoses(a, b, 2)).toEqual(misturarPoses(a, b, 1));
    expect(suavizar(-1)).toBe(0);
    expect(suavizar(2)).toBe(1);
  });
  it("soma uma pose por cima da outra", () => {
    expect(somarPoses(a, b).ombroE).toEqual([90, 0, 40]);
    expect(a.ombroE).toEqual([0, 0, 10]);
  });
});
