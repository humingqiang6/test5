using Microsoft.AspNetCore.Mvc;

namespace MyApi.Controllers
{
    [ApiController]
    [Route("api/[controller]")]
    public class ValuesController : ControllerBase
    {
        private static readonly string[] Summaries = new[]
        {
            "Freezing", "Bracing", "Chilly", "Cool", "Mild", "Warm", "Balmy", "Hot", "Sweltering", "Scorching"
        };

        private readonly ILogger<ValuesController> _logger;

        public ValuesController(ILogger<ValuesController> logger)
        {
            _logger = logger;
        }

        /// <summary>
        /// Gets a list of weather forecasts
        /// </summary>
        [HttpGet]
        public IEnumerable<WeatherForecast> Get()
        {
            return Enumerable.Range(1, 5).Select(index => new WeatherForecast
            {
                Date = DateTime.Now.AddDays(index),
                TemperatureC = Random.Shared.Next(-20, 55),
                Summary = Summaries[Random.Shared.Next(Summaries.Length)]
            })
            .ToArray();
        }

        /// <summary>
        /// Gets a specific item by ID
        /// </summary>
        /// <param name="id">The ID of the item</param>
        [HttpGet("{id}")]
        public ActionResult<string> Get(int id)
        {
            if (id < 0 || id >= Summaries.Length)
            {
                return NotFound();
            }
            
            return Summaries[id];
        }

        /// <summary>
        /// Creates a new item
        /// </summary>
        /// <param name="value">The value to create</param>
        [HttpPost]
        public IActionResult Post([FromBody] string value)
        {
            // In a real application, you would add the value to your data store
            return CreatedAtAction(nameof(Get), new { id = Summaries.Length }, value);
        }

        /// <summary>
        /// Updates an existing item
        /// </summary>
        /// <param name="id">The ID of the item to update</param>
        /// <param name="value">The updated value</param>
        [HttpPut("{id}")]
        public IActionResult Put(int id, [FromBody] string value)
        {
            // In a real application, you would update the value in your data store
            return NoContent();
        }

        /// <summary>
        /// Deletes an item
        /// </summary>
        /// <param name="id">The ID of the item to delete</param>
        [HttpDelete("{id}")]
        public IActionResult Delete(int id)
        {
            // In a real application, you would delete the item from your data store
            return NoContent();
        }
    }

    public class WeatherForecast
    {
        public DateTime Date { get; set; }
        public int TemperatureC { get; set; }
        public string? Summary { get; set; }
        public int TemperatureF => 32 + (int)(TemperatureC / 0.5556);
    }
}