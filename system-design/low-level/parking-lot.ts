/**
 * Parking Lot System — Low-Level Design
 *
 * Requirements:
 * - Multiple floors, multiple spots per floor
 * - Spot sizes: compact, large, handicapped, motorcycle
 * - Vehicle types: Car, Truck, Motorcycle, EV
 * - Ticket generation on entry
 * - Payment calculation by duration + spot type
 * - Spot availability tracking in real time
 *
 * ┌─────────────────────────────────────────────────────┐
 * │                    Class Diagram                    │
 * └─────────────────────────────────────────────────────┘
 *
 * ┌──────────────┐       ┌─────────────────┐
 * │   Vehicle    │       │  ParkingSpot    │
 * │──────────────│       │─────────────────│
 * │ plate:string │       │ id:string       │
 * │ type:Vehicle │       │ floor:number    │
 * │ type         │       │ size:SpotSize   │
 * └──────┬───────┘       │ isOccupied:bool │
 *        │               │ vehicle:Vehicle?│
 *        │               └────────┬────────┘
 *        │                        │
 * ┌──────┴───────┐     ┌──────────┴──────────┐
 * │  Ticket      │     │   ParkingFloor      │
 * │──────────────│     │─────────────────────│
 * │ id:string    │     │ floorNumber:number  │
 * │ vehicle:Veh  │     │ spots:ParkingSpot[] │
 * │ spot:ParkSp  │     └──────────┬──────────┘
 * │ entryTime:dt │                │
 * │ exitTime:dt? │     ┌──────────┴──────────┐
 * │ fee:number?  │     │   ParkingLot        │
 * └──────────────┘     │─────────────────────│
 *                      │ floors:ParkingFloor │
 *                      │ tickets:Ticket[]    │
 *                      │ parkVehicle()       │
 *                      │ exitVehicle()       │
 *                      │ getAvailability()   │
 *                      └─────────────────────┘
 */

enum VehicleType {
  Car,
  Truck,
  Motorcycle,
  EV,
}

enum SpotSize {
  Compact,
  Large,
  Handicapped,
  Motorcycle,
}

const SPOT_SIZE_MAP: Record<VehicleType, SpotSize> = {
  [VehicleType.Car]: SpotSize.Compact,
  [VehicleType.Truck]: SpotSize.Large,
  [VehicleType.Motorcycle]: SpotSize.Motorcycle,
  [VehicleType.EV]: SpotSize.Compact,
};

const HOURLY_RATES: Record<SpotSize, number> = {
  [SpotSize.Compact]: 20,
  [SpotSize.Large]: 40,
  [SpotSize.Handicapped]: 10,
  [SpotSize.Motorcycle]: 10,
};

class Vehicle {
  constructor(
    public readonly plate: string,
    public readonly type: VehicleType
  ) {}
}

class ParkingSpot {
  public isOccupied = false;
  public vehicle: Vehicle | null = null;

  constructor(
    public readonly id: string,
    public readonly floor: number,
    public readonly size: SpotSize
  ) {}

  canFit(vehicle: Vehicle): boolean {
    return SPOT_SIZE_MAP[vehicle.type] === this.size;
  }

  park(vehicle: Vehicle): void {
    if (this.isOccupied) throw new Error(`Spot ${this.id} is occupied`);
    this.vehicle = vehicle;
    this.isOccupied = true;
  }

  vacate(): void {
    this.vehicle = null;
    this.isOccupied = false;
  }
}

class ParkingFloor {
  public readonly spots: ParkingSpot[] = [];

  constructor(public readonly floorNumber: number) {}

  addSpot(spot: ParkingSpot): void {
    this.spots.push(spot);
  }

  findAvailable(vehicle: Vehicle): ParkingSpot | null {
    return (
      this.spots.find(
        (s) => !s.isOccupied && s.canFit(vehicle)
      ) ?? null
    );
  }

  getAvailability(): Record<SpotSize, number> {
    const counts: Record<string, number> = {};
    for (const s of Object.values(SpotSize)) {
      counts[s] = 0;
    }
    for (const spot of this.spots) {
      if (!spot.isOccupied) counts[spot.size]++;
    }
    return counts as Record<SpotSize, number>;
  }
}

class Ticket {
  public exitTime: Date | null = null;
  public fee: number | null = null;
  public readonly entryTime = new Date();

  constructor(
    public readonly id: string,
    public readonly vehicle: Vehicle,
    public readonly spot: ParkingSpot
  ) {}
}

class ParkingLot {
  private readonly floors: ParkingFloor[] = [];
  private readonly tickets: Map<string, Ticket> = new Map();
  private ticketCounter = 0;

  constructor(public readonly name: string) {}

  addFloor(floor: ParkingFloor): void {
    this.floors.push(floor);
  }

  parkVehicle(vehicle: Vehicle): Ticket {
    for (const floor of this.floors) {
      const spot = floor.findAvailable(vehicle);
      if (spot) {
        spot.park(vehicle);
        const ticket = new Ticket(
          `TICK-${++this.ticketCounter}`,
          vehicle,
          spot
        );
        this.tickets.set(ticket.id, ticket);
        console.log(
          `Vehicle ${vehicle.plate} parked at ${spot.id} on floor ${floor.floorNumber}`
        );
        return ticket;
      }
    }
    throw new Error("No available spot found");
  }

  exitVehicle(ticketId: string): number {
    const ticket = this.tickets.get(ticketId);
    if (!ticket) throw new Error("Invalid ticket");
    if (ticket.exitTime) throw new Error("Vehicle already exited");

    ticket.exitTime = new Date();
    ticket.spot.vacate();

    const hours = Math.max(
      1,
      Math.ceil(
        (ticket.exitTime.getTime() - ticket.entryTime.getTime()) /
          3600000
      )
    );
    ticket.fee = hours * HOURLY_RATES[ticket.spot.size];
    console.log(
      `Vehicle ${ticket.vehicle.plate} exited. Fee: Rs.${ticket.fee}`
    );
    return ticket.fee;
  }

  getAvailability(): Map<number, Record<SpotSize, number>> {
    const result = new Map<number, Record<SpotSize, number>>();
    for (const floor of this.floors) {
      result.set(floor.floorNumber, floor.getAvailability());
    }
    return result;
  }
}

// Demo
const lot = new ParkingLot("Central Parking");
const floor1 = new ParkingFloor(1);
floor1.addSpot(new ParkingSpot("A1", 1, SpotSize.Compact));
floor1.addSpot(new ParkingSpot("A2", 1, SpotSize.Compact));
floor1.addSpot(new ParkingSpot("A3", 1, SpotSize.Large));
floor1.addSpot(new ParkingSpot("A4", 1, SpotSize.Handicapped));
const floor2 = new ParkingFloor(2);
floor2.addSpot(new ParkingSpot("B1", 2, SpotSize.Motorcycle));
floor2.addSpot(new ParkingSpot("B2", 2, SpotSize.Compact));
lot.addFloor(floor1);
lot.addFloor(floor2);

const car = new Vehicle("KA-01-1234", VehicleType.Car);
const bike = new Vehicle("KA-01-5678", VehicleType.Motorcycle);
const truck = new Vehicle("KA-01-9012", VehicleType.Truck);

const t1 = lot.parkVehicle(car);
const t2 = lot.parkVehicle(bike);
console.log("Availability:", lot.getAvailability());
const t3 = lot.parkVehicle(truck);
console.log("Availability after truck:", lot.getAvailability());

lot.exitVehicle(t1.id);
console.log("Availability after exit:", lot.getAvailability());
