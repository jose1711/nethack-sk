import morfologik.stemming.*; import java.nio.file.*; import java.io.*;
public class Dump { public static void main(String[] a) throws Exception {
 Dictionary d=Dictionary.read(Paths.get(a[0])); PrintStream o=new PrintStream(new BufferedOutputStream(new FileOutputStream(a[1]),1<<20),false,"UTF-8");
 for (WordData w: new DictionaryLookup(d)) o.println(w.getWord()+"\t"+w.getStem()+"\t"+w.getTag()); o.close(); } }
