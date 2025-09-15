// Point structure in Zig
const std = @import("std");

pub const Point = struct {
    x: f32,
    y: f32,
    z: f32,

    // Function to create a new point
    pub fn init(x: f32, y: f32, z: f32) Point {
        return Point{ .x = x, .y = y, .z = z };
    }

    // Function to calculate distance from origin
    pub fn distanceFromOrigin(self: Point) f32 {
        return std.math.sqrt(self.x * self.x + self.y * self.y + self.z * self.z);
    }

    // Function to print point information
    pub fn print(self: Point) void {
        std.debug.print("Point({d}, {d}, {d})\n", .{ self.x, self.y, self.z });
    }
};

// Example usage
pub fn main() void {
    var point = Point.init(1.0, 2.0, 3.0);
    point.print();
    std.debug.print("Distance from origin: {d}\n", .{point.distanceFromOrigin()});
}