import 'dart:math';
import 'dart:convert';
import 'package:http/http.dart' as http;

/// Generates a random string of the specified [length].
String _generateRandomString(int length) {
  final random = Random();
  const characters = 'abcdefghijklmnopqrstuvwxyz0123456789';
  return String.fromCharCodes(
    Iterable.generate(
      length,
      (_) => characters.codeUnitAt(random.nextInt(characters.length)),
    ),
  );
}

/// Fetches data from a public API and saves it to a file with a random name.
Future<void> fetchAndSaveData() async {
  try {
    // 1. Fetch data from the API
    final url = Uri.parse('https://jsonplaceholder.typicode.com/posts/1');
    final response = await http.get(url);

    if (response.statusCode == 200) {
      // 2. Decode the JSON response
      final jsonData = jsonDecode(response.body);

      // 3. Generate a random file name
      final randomFileName = 'data_${_generateRandomString(8)}.dart';

      // 4. Create the Dart code string
      final fileContent = '''
// Data fetched from $url
final Map<String, dynamic> fetchedData = ${jsonData.toString()};''';

      // 5. Write the content to the file
      await File(randomFileName).writeAsString(fileContent);
      print('Data successfully saved to $randomFileName');
    } else {
      print('Failed to load data: ${response.statusCode}');
    }
  } catch (error) {
    print('An error occurred: $error');
  }
}