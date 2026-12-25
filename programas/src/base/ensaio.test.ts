import { describe, expect, it } from "vitest";
import { PLANOS } from "../ensaios/exemplo/planos";
import { abertura, conferirPlanos, lente, planoEm } from "./ensaio";

describe("ensaio", () => {
  it("a conta da lente vai e volta", () => {
    for (const mm of [24, 50, 85]) expect(lente(abertura(mm, 16 / 9), 16 / 9)).toBeCloseTo(mm, 6);
    expect(abertura(41, 16 / 9)).toBeCloseTo(27.7, 0);
  });
  it("os planos do exemplo fecham, sem buraco", () => expect(conferirPlanos(PLANOS)).toEqual([]));
  it("acha buraco e nome repetido", () => {
    const [a, b, c] = PLANOS;
    expect(conferirPlanos([a, c])).toHaveLength(1);
    expect(conferirPlanos([a, { ...b, nome: a.nome }, c])).toHaveLength(1);
  });
  it("o corte pertence ao plano seguinte", () => {
    expect(planoEm(PLANOS, 2.99).nome).toBe("01-encontro");
    expect(planoEm(PLANOS, 3).nome).toBe("02-rosto-da-ana");
    expect(planoEm(PLANOS, 99).nome).toBe("03-aperto-de-mao");
  });
});
