
using System;
using System.Diagnostics;

namespace Program
{
    internal class Spiral
    {
        static void Main(string[] args)
        {
            var watch = Stopwatch.StartNew();

            int size = 999;
            int s = size / 2;

            long total = (4L * s * s * (s + 1) * (2 * s + 1)) / 6;
            total += (long)s * (s + 1) / 2;
            total += s;

            total *= 4;
            total += 1;

            watch.Stop();
            Console.WriteLine($"Total: {total}");
            Console.WriteLine($"Time: {watch.ElapsedMilliseconds} ms");
        }
    }
}
